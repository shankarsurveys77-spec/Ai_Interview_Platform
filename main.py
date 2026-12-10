import random
from pathlib import Path

from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session
from sqlalchemy import func

from database import Base, engine, get_db
from models import User, Interview
from auth import (
    hash_password, verify_password, create_session,
    get_user_from_token, delete_session
)
from questions import questions
from evaluator import evaluate_answer


# APP SETUP

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="AI Interview Practice Platform")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

Base.metadata.create_all(bind=engine)


# COMMON HELPERS

def current_user(request, db):
    return get_user_from_token(db, request.cookies.get("session_token"))


def login_redirect():
    return RedirectResponse("/login", status_code=303)


def set_login_cookie(response, token):
    response.set_cookie(
        "session_token", token,
        httponly=True, secure=False,
        samesite="lax", max_age=604800
    )
    return response


def get_interview(db, interview_id, user_id):
    return db.query(Interview).filter(
        Interview.id == interview_id,
        Interview.user_id == user_id
    ).first()


def render(request, page, user=None, **context):
    return templates.TemplateResponse(
        request=request,
        name=page,
        context={"request": request, "user": user, **context}
    )


# HOME

@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    category_stats = {}

    for category in questions:
        average = None
        if user:
            average = db.query(func.avg(Interview.score)).filter(
                Interview.user_id == user.id,
                Interview.category == category,
                Interview.score.isnot(None)
            ).scalar()

        if average is None:
            score, percentage = 0, 0
            status, score_class = "Not started", "score-not-started"
        else:
            score = round(float(average), 1)
            percentage = min(100, max(3, round(score * 10)))
            status = f"{score}/10 average"
            score_class = (
                "score-low" if score <= 3 else
                "score-average" if score <= 5 else
                "score-good" if score <= 7 else
                "score-excellent"
            )

        category_stats[category] = {
            "score": score,
            "percentage": percentage,
            "status": status,
            "score_class": score_class
        }

    return render(request, "index.html", user, category_stats=category_stats)


# REGISTER

@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return render(request, "register.html", error=None)


@app.post("/register")
def register_user(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    name, email = name.strip(), email.strip().lower()

    if not name or "@" not in email or "." not in email.split("@")[-1]:
        error = "Please enter a valid name and email."
    elif len(password) < 8:
        error = "Password must contain at least 8 characters."
    elif db.query(User).filter(User.email == email).first():
        error = "Email already registered."
    else:
        error = None

    if error:
        return render(request, "register.html", error=error, status_code=400)

    user = User(name=name, email=email, password=hash_password(password))
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_session(db, user)
    return set_login_cookie(RedirectResponse("/dashboard", status_code=303), token)


# LOGIN

@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return render(request, "login.html", error=None)


@app.post("/login")
def login_user(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == email.strip().lower()
    ).first()

    if not user or not verify_password(password, user.password):
        return render(
            request, "login.html",
            error="Invalid email or password.",
            status_code=401
        )

    token = create_session(db, user)
    return set_login_cookie(RedirectResponse("/dashboard", status_code=303), token)


# LOGOUT

@app.post("/logout")
def logout(request: Request, db: Session = Depends(get_db)):
    delete_session(db, request.cookies.get("session_token"))
    response = RedirectResponse("/login", status_code=303)
    response.delete_cookie("session_token")
    return response


# DASHBOARD

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    attempts = db.query(Interview).filter(
        Interview.user_id == user.id
    )

    return render(
        request, "dashboard.html", user,
        total_attempts=attempts.count(),
        recent_attempts=attempts.order_by(
            Interview.created_at.desc()
        ).limit(5).all(),
        categories=list(questions.keys())
    )


# INTERVIEW QUESTION

@app.get("/interview/{category}", response_class=HTMLResponse)
def interview_page(
    request: Request,
    category: str,
    db: Session = Depends(get_db)
):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    if category not in questions:
        return RedirectResponse("/dashboard", status_code=303)

    return render(
        request, "interview.html", user,
        category=category,
        question=random.choice(questions[category])
    )

# NEXT QUESTION

@app.get("/interview/{category}/next/{interview_id}", response_class=HTMLResponse)
def next_question(
    request: Request,
    category: str,
    interview_id: int,
    db: Session = Depends(get_db)
):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    if category not in questions:
        return RedirectResponse("/dashboard", status_code=303)

    previous_interview = get_interview(db, interview_id, user.id)

    if not previous_interview or previous_interview.category != category:
        return RedirectResponse("/dashboard", status_code=303)

    
    available_questions = [
        q for q in questions[category]
        if q != previous_interview.question
    ]


    if not available_questions:
        available_questions = questions[category]

    selected_question = random.choice(available_questions)

    return render(
        request,
        "interview.html",
        user,
        category=category,
        question=selected_question
    )


# SUBMIT ANSWER

@app.post("/interview/{category}")
def submit_answer(
    request: Request,
    category: str,
    question: str = Form(...),
    answer: str = Form(...),
    db: Session = Depends(get_db)
):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    if category not in questions or question not in questions[category]:
        return RedirectResponse("/dashboard", status_code=303)

    answer = answer.strip()
    if not answer:
        return RedirectResponse(f"/interview/{category}", status_code=303)

    result = evaluate_answer(category, question, answer)
    interview = Interview(
        user_id=user.id,
        category=category,
        question=question,
        answer=answer,
        score=result["score"],
        feedback=result["feedback"]
    )

    db.add(interview)
    db.commit()
    db.refresh(interview)

    return RedirectResponse(f"/result/{interview.id}", status_code=303)


# RESULT

@app.get("/result/{interview_id}", response_class=HTMLResponse)
def result_page(
    request: Request,
    interview_id: int,
    db: Session = Depends(get_db)
):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    interview = get_interview(db, interview_id, user.id)
    if not interview:
        return RedirectResponse("/history", status_code=303)

    return render(request, "result.html", user, interview=interview)


# EDIT INTERVIEW

@app.get("/result/{interview_id}/edit", response_class=HTMLResponse)
def edit_interview_page(
    request: Request,
    interview_id: int,
    db: Session = Depends(get_db)
):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    interview = get_interview(db, interview_id, user.id)
    if not interview:
        return RedirectResponse("/history", status_code=303)

    return render(
        request, "edit_interview.html", user,
        interview=interview, error=None
    )


# UPDATE ANSWER

@app.post("/result/{interview_id}/edit")
def update_interview(
    request: Request,
    interview_id: int,
    answer: str = Form(...),
    db: Session = Depends(get_db)
):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    interview = get_interview(db, interview_id, user.id)
    if not interview:
        return RedirectResponse("/history", status_code=303)

    answer = answer.strip()
    if not answer:
        return render(
            request, "edit_interview.html", user,
            interview=interview,
            error="Answer cannot be empty.",
            status_code=400
        )

    result = evaluate_answer(interview.category, interview.question, answer)
    interview.answer = answer
    interview.score = result["score"]
    interview.feedback = result["feedback"]

    db.commit()
    db.refresh(interview)

    return RedirectResponse(f"/result/{interview.id}", status_code=303)


# HISTORY

@app.get("/history", response_class=HTMLResponse)
def history(request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    interviews = db.query(Interview).filter(
        Interview.user_id == user.id
    ).order_by(Interview.created_at.desc()).all()

    return render(request, "history.html", user, interviews=interviews)


# DELETE INTERVIEW

@app.post("/history/{interview_id}/delete")
def delete_history(
    request: Request,
    interview_id: int,
    db: Session = Depends(get_db)
):
    user = current_user(request, db)
    if not user:
        return login_redirect()

    interview = get_interview(db, interview_id, user.id)
    if interview:
        db.delete(interview)
        db.commit()

    return RedirectResponse("/history", status_code=303)