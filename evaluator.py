import re

ANSWER_KEY = {

    # ================= PYTHON =================

    "Python": {

        "What is Python?": {
            "answer": "Python is a high-level, interpreted, general-purpose programming language known for its simple syntax and readability.",
            "keywords": ["high-level", "interpreted", "programming", "language", "simple", "syntax", "readability"]
        },

        "What is the difference between list and tuple?": {
            "answer": "A list is mutable, meaning it can be changed. A tuple is immutable, meaning it cannot be changed after creation.",
            "keywords": ["list", "tuple", "mutable", "immutable", "change", "ordered"]
        },

        "What are Python decorators?": {
            "answer": "Decorators are functions that modify or extend the behavior of another function without changing its original code.",
            "keywords": ["functions", "modify", "behavior", "another", "function", "wrapper"]
        },

        "Explain inheritance in Python.": {
            "answer": "Inheritance is an OOP concept where a child class inherits properties and methods from a parent class.",
            "keywords": ["oop", "class", "child", "parent", "inherits", "properties", "methods"]
        },

        "What is exception handling?": {
            "answer": "Exception handling is used to handle runtime errors using try, except, else and finally blocks.",
            "keywords": ["errors", "try", "except", "finally", "runtime", "handle"]
        },

        "What are Python functions?": {
            "answer": "Functions are reusable blocks of code that perform specific tasks. They are defined using the def keyword.",
            "keywords": ["reusable", "code", "tasks", "def", "parameters", "return"]
        },

        "What is a dictionary in Python?": {
            "answer": "A dictionary is a mutable collection that stores data in key-value pairs.",
            "keywords": ["dictionary", "mutable", "key", "value", "pairs", "collection"]
        },

        "Explain OOP concepts in Python.": {
            "answer": "OOP stands for Object Oriented Programming. Its main concepts are encapsulation, inheritance, polymorphism and abstraction.",
            "keywords": ["object", "class", "encapsulation", "inheritance", "polymorphism", "abstraction"]
        }
    },


    # ================= SQL =================

    "SQL": {

        "What is SQL?": {
            "answer": "SQL stands for Structured Query Language. It is used to store, retrieve, manage and manipulate data in relational databases.",
            "keywords": ["structured", "query", "language", "store", "retrieve", "manage", "data", "database"]
        },

        "What is a primary key?": {
            "answer": "A primary key uniquely identifies each record in a database table. It cannot contain duplicate or NULL values.",
            "keywords": ["unique", "identifies", "record", "table", "duplicate", "null"]
        },

        "What is a foreign key?": {
            "answer": "A foreign key is a column that creates a relationship between two tables by referencing a key in another table.",
            "keywords": ["foreign", "key", "relationship", "tables", "references", "primary"]
        },

        "What is the difference between DELETE and DROP?": {
            "answer": "DELETE removes rows from a table and can use a WHERE condition. DROP removes the entire database object such as a table.",
            "keywords": ["delete", "rows", "where", "drop", "table", "structure"]
        },

        "Explain SQL joins.": {
            "answer": "SQL joins combine rows from two or more tables using related columns. Common joins include INNER JOIN, LEFT JOIN, RIGHT JOIN and FULL JOIN.",
            "keywords": ["joins", "combine", "tables", "related", "inner", "left", "right", "full"]
        },

        "What is normalization?": {
            "answer": "Normalization is the process of organizing database tables to reduce data redundancy and improve data integrity.",
            "keywords": ["organizing", "tables", "redundancy", "data", "integrity", "database"]
        },

        "What is GROUP BY?": {
            "answer": "GROUP BY groups rows with the same values into summary rows. It is commonly used with aggregate functions such as COUNT, SUM and AVG.",
            "keywords": ["groups", "rows", "values", "aggregate", "count", "sum", "avg"]
        },

        "What is the difference between WHERE and HAVING?": {
            "answer": "WHERE filters individual rows before grouping. HAVING filters groups after GROUP BY is applied.",
            "keywords": ["where", "having", "filters", "rows", "groups", "group by"]
        }
    },


    # ================= FASTAPI =================

    "FastAPI": {

        "What is FastAPI?": {
            "answer": "FastAPI is a modern Python web framework used to build APIs. It supports automatic documentation, type hints and data validation.",
            "keywords": ["python", "framework", "web", "api", "documentation", "validation", "type hints"]
        },

        "What is an API?": {
            "answer": "API stands for Application Programming Interface. It allows different software applications to communicate with each other.",
            "keywords": ["application", "programming", "interface", "software", "communicate", "applications"]
        },

        "What is dependency injection?": {
            "answer": "Dependency injection is a technique where required dependencies are provided to a function or class instead of creating them internally. FastAPI uses Depends.",
            "keywords": ["dependencies", "provided", "function", "class", "fastapi", "depends"]
        },

        "What is Pydantic?": {
            "answer": "Pydantic is a Python library used for data validation and serialization using Python type annotations.",
            "keywords": ["python", "library", "validation", "serialization", "data", "types"]
        },

        "What is the difference between GET and POST?": {
            "answer": "GET is used to retrieve data from a server. POST is used to send data to a server, often to create a resource.",
            "keywords": ["get", "retrieve", "data", "post", "send", "server", "create"]
        },

        "What is a REST API?": {
            "answer": "A REST API is an architectural style for communication between applications over HTTP using methods such as GET, POST, PUT and DELETE.",
            "keywords": ["rest", "api", "http", "get", "post", "put", "delete", "communication"]
        },

        "What is middleware?": {
            "answer": "Middleware is code that runs during the request and response processing cycle. It can inspect or modify requests and responses.",
            "keywords": ["middleware", "request", "response", "processing", "cycle", "modify"]
        },

        "What is SQLAlchemy?": {
            "answer": "SQLAlchemy is a Python SQL toolkit and ORM that allows developers to interact with relational databases using Python objects.",
            "keywords": ["python", "sql", "toolkit", "orm", "database", "objects", "relational"]
        }
    },


    # ================= HR =================

    "HR": {

        "Tell me about yourself.": {
            "answer": "Introduce your education, technical skills, projects, strengths and career goals.",
            "keywords": ["education", "skills", "projects", "strengths", "goals"]
        },

        "Why should we hire you?": {
            "answer": "Explain your technical skills, willingness to learn, problem-solving ability and how you can contribute to the company.",
            "keywords": ["skills", "learn", "problem", "solving", "contribute", "company"]
        },

        "What are your strengths?": {
            "answer": "Describe your strengths with examples, such as communication, teamwork, adaptability and problem-solving.",
            "keywords": ["communication", "teamwork", "adaptability", "problem", "solving"]
        },

        "Where do you see yourself in five years?": {
            "answer": "Explain your goal of developing technical expertise, taking responsibilities and growing professionally within the organization.",
            "keywords": ["technical", "expertise", "responsibilities", "professional", "growth", "organization"]
        },

        "Why do you want to join our company?": {
            "answer": "Explain your interest in the company, its work culture, learning opportunities and how your skills match its requirements.",
            "keywords": ["company", "culture", "learning", "opportunities", "skills", "requirements"]
        },

        "How do you handle pressure?": {
            "answer": "Explain how you stay calm, prioritize tasks, manage time and focus on solutions when working under pressure.",
            "keywords": ["calm", "prioritize", "tasks", "time", "solutions", "pressure"]
        },

        "What are your career goals?": {
            "answer": "Describe your short-term and long-term goals, technical development and professional growth.",
            "keywords": ["short-term", "long-term", "technical", "development", "professional", "growth"]
        },

        "Are you comfortable working in a team?": {
            "answer": "Explain that you are comfortable working in a team, communicating with others, sharing ideas and achieving common goals.",
            "keywords": ["team", "communication", "sharing", "ideas", "goals", "collaboration"]
        }
    }
}


# ================= EVALUATION FUNCTION =================

def evaluate_answer(category, question, user_answer):

    question_data = ANSWER_KEY.get(category, {}).get(question)

    if not question_data:
        return {
            "score": None,
            "feedback": "Evaluation is not available for this question yet."
        }

    if not user_answer or not user_answer.strip():
        return {
            "score": 0,
            "feedback": "No answer provided. Please try answering the question."
        }

    expected_answer = question_data["answer"]
    keywords = question_data["keywords"]

    # Convert answer into lowercase words
    answer_words = set(
        re.findall(r"\b[\w-]+\b", user_answer.lower())
    )

    # Find matching keywords
    matched = [
        word for word in keywords
        if word.lower() in answer_words
    ]

    missing = [
        word for word in keywords
        if word.lower() not in answer_words
    ]

    # Calculate score
    score = round(
        (len(matched) / len(keywords)) * 10
    )

    # Generate feedback
    if score >= 8:
        message = "Excellent! You covered most important concepts."
    elif score >= 6:
        message = "Good answer! Try adding a few more details."
    elif score >= 4:
        message = "Average answer. Improve your technical explanation."
    else:
        message = "Needs improvement. Study the expected answer and try again."

    feedback = f"""
{message}

Score: {score}/10

Matched Keywords:
{', '.join(matched) if matched else 'None'}

Missing Keywords:
{', '.join(missing) if missing else 'None'}

Expected Answer:
{expected_answer}
"""

    return {
        "score": score,
        "feedback": feedback
    }