import hashlib
import secrets

from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from models import User, LoginSession


def hash_password(password: str):

    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        600000
    ).hex()

    return salt + "$" + password_hash


def verify_password(password: str, stored_password: str):

    try:
        salt, saved_hash = stored_password.split("$", 1)

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            600000
        ).hex()

        return secrets.compare_digest(
            new_hash,
            saved_hash
        )

    except ValueError:
        return False


def hash_session_token(token: str):

    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()


def create_session(db: Session, user: User):

    token = secrets.token_urlsafe(32)

    token_hash = hash_session_token(token)

    session = LoginSession(
        user_id=user.id,
        token_hash=token_hash,
        expires_at=datetime.utcnow() + timedelta(days=7)
    )

    db.add(session)
    db.commit()

    return token

def get_user_from_token(db: Session, token: str):

    if not token:
        return None

    token_hash = hash_session_token(token)

    session = db.query(LoginSession).filter(
        LoginSession.token_hash == token_hash
    ).first()

    if not session:
        return None

    if session.expires_at <= datetime.utcnow():

        db.delete(session)
        db.commit()

        return None

    user = db.query(User).filter(
        User.id == session.user_id
    ).first()

    return user


def delete_session(db: Session, token: str):

    if not token:
        return

    token_hash = hash_session_token(token)

    session = db.query(LoginSession).filter(
        LoginSession.token_hash == token_hash
    ).first()

    if session:
        db.delete(session)
        db.commit()