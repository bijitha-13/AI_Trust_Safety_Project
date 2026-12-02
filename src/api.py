
from pathlib import Path

import joblib
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Find project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "database" / "trust_safety.db"

# Load trained ML model and TF-IDF vectorizer
model = joblib.load(PROJECT_ROOT / "data" / "trained_model.pkl")
vectorizer = joblib.load(PROJECT_ROOT / "data" / "tfidf_vectorizer.pkl")

app = FastAPI(title="AI Trust & Safety API")

risk_weights = {
    "Normal": 0,
    "Spam": 40,
    "Scam": 80,
    "Harmful": 100
}


class CommentRequest(BaseModel):
    comment: str = Field(min_length=1, max_length=2000)

class InvestigationNoteRequest(BaseModel):
    case_id: int
    note: str = Field(min_length=1, max_length=1000)

def get_risk_level(score):
    if score < 20:
        return "Low"
    elif score < 50:
        return "Medium"
    elif score < 80:
        return "High"
    else:
        return "Critical"


@app.get("/")
def home():
    return {"message": "AI Trust & Safety API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/investigations")
def get_investigations():

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM investigations
        """)

        records = cursor.fetchall()

    investigations = []

    for record in records:

        investigations.append({
            "case_id": record[0],
            "comment": record[1],
            "predicted_category": record[2],
            "risk_score": record[3],
            "risk_level": record[4],
            "case_status": record[5]
        })

    return {
        "total_cases": len(investigations),
        "investigations": investigations
    }
@app.put("/investigations/{case_id}/status")
def update_investigation_status(case_id: int, new_status: str):

    allowed_statuses = ["Open", "Under Review", "Closed"]

    if new_status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid case status."
        )

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE investigations
            SET case_status = ?
            WHERE case_id = ?
        """, (new_status, case_id))

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Investigation not found."
            )

    return {
        "message": "Investigation status updated successfully.",
        "case_id": case_id,
        "new_status": new_status
    }


@app.get("/investigations/status/{status}")
def get_investigations_by_status(status: str):

    allowed_statuses = ["Open", "Under Review", "Closed"]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid investigation status."
        )

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM investigations
            WHERE case_status = ?
        """, (status,))

        records = cursor.fetchall()

    investigations = []

    for record in records:

        investigations.append({
            "case_id": record[0],
            "comment": record[1],
            "predicted_category": record[2],
            "risk_score": record[3],
            "risk_level": record[4],
            "case_status": record[5]
        })

    return {
        "total_cases": len(investigations),
        "status_filter": status,
        "investigations": investigations
    }


@app.get("/investigations/search")
def search_investigations(keyword: str):

    keyword = keyword.strip()

    if not keyword:
        raise HTTPException(
            status_code=400,
            detail="Search keyword cannot be empty."
        )

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM investigations
            WHERE comment LIKE ?
        """, (f"%{keyword}%",))

        records = cursor.fetchall()

    investigations = []

    for record in records:

        investigations.append({
            "case_id": record[0],
            "comment": record[1],
            "predicted_category": record[2],
            "risk_score": record[3],
            "risk_level": record[4],
            "case_status": record[5]
        })

    return {
        "total_cases": len(investigations),
        "search_keyword": keyword,
        "investigations": investigations
    }


@app.get("/investigations/sort-by-risk")
def sort_investigations_by_risk():

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM investigations
            ORDER BY risk_score DESC
        """)

        records = cursor.fetchall()

    investigations = []

    for record in records:

        investigations.append({
            "case_id": record[0],
            "comment": record[1],
            "predicted_category": record[2],
            "risk_score": record[3],
            "risk_level": record[4],
            "case_status": record[5]
        })

    return {
        "total_cases": len(investigations),
        "sort_order": "Highest risk to lowest risk",
        "investigations": investigations
    }

@app.get("/investigations/page")
def get_investigations_page(limit: int = 2, offset: int = 0):

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM investigations
            ORDER BY case_id ASC
            LIMIT ? OFFSET ?
        """, (limit, offset))

        records = cursor.fetchall()

    investigations = []

    for record in records:

        investigations.append({
            "case_id": record[0],
            "comment": record[1],
            "predicted_category": record[2],
            "risk_score": record[3],
            "risk_level": record[4],
            "case_status": record[5]
        })

    return {
        "total_returned": len(investigations),
        "limit": limit,
        "offset": offset,
        "investigations": investigations
    }

@app.get("/investigations/statistics/category")
def get_category_statistics():

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT predicted_category, COUNT(*)
            FROM investigations
            GROUP BY predicted_category
        """)

        records = cursor.fetchall()

    statistics = []

    for record in records:

        statistics.append({
            "category": record[0],
            "total_cases": record[1]
        })

    return {
        "category_statistics": statistics
    }

@app.get("/investigations/statistics/risk")
def get_risk_statistics():

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT risk_level, COUNT(*)
            FROM investigations
            GROUP BY risk_level
        """)

        records = cursor.fetchall()

    statistics = []

    for record in records:

        statistics.append({
            "risk_level": record[0],
            "total_cases": record[1]
        })

    return {
        "risk_statistics": statistics
    }

@app.get("/investigations/{case_id}")
def get_investigation(case_id: int):

    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM investigations WHERE case_id = ?",
            (case_id,)
        )

        record = cursor.fetchone()

    if record is None:
        raise HTTPException(status_code=404, detail="Investigation not found.")

    return {
        "case_id": record[0],
        "comment": record[1],
        "predicted_category": record[2],
        "risk_score": record[3],
        "risk_level": record[4],
        "case_status": record[5]
    }

@app.post("/analyze")
def analyze_comment(request: CommentRequest):

    comment = request.comment.strip()

    if not comment:
        raise HTTPException(
            status_code=400,
            detail="Comment cannot contain only spaces."
        )

    comment_tfidf = vectorizer.transform([comment])

    prediction = model.predict(comment_tfidf)[0]

    probabilities = model.predict_proba(comment_tfidf)[0]

    risk_score = sum(
        probability * risk_weights[category]
        for category, probability in zip(model.classes_, probabilities)
    )

    risk_score = round(float(risk_score), 2)

    risk_level = get_risk_level(risk_score)
        # Save investigation into SQLite database

    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO investigations
            (comment, predicted_category, risk_score, risk_level, case_status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            comment,
            prediction,
            risk_score,
            risk_level,
            "Open"
        ))

        case_id = cursor.lastrowid

    return {
        "case_id": case_id,
    "comment": comment,
    "predicted_category": prediction,
    "risk_score": risk_score,
    "risk_level": risk_level,
    "case_status": "Open",
    "category_probabilities": {
        category: round(float(probability), 4)
        for category, probability in zip(model.classes_, probabilities)
    }
}

@app.get("/investigations/risk/{risk_level}")
def get_investigations_by_risk(risk_level: str):

    allowed_levels = ["Low", "Medium", "High", "Critical"]

    if risk_level not in allowed_levels:
        raise HTTPException(
            status_code=400,
            detail="Invalid risk level."
        )

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM investigations
            WHERE risk_level = ?
        """, (risk_level,))

        records = cursor.fetchall()

    investigations = []

    for record in records:

        investigations.append({
            "case_id": record[0],
            "comment": record[1],
            "predicted_category": record[2],
            "risk_score": record[3],
            "risk_level": record[4],
            "case_status": record[5]
        })

    return {
        "total_cases": len(investigations),
        "risk_filter": risk_level,
        "investigations": investigations
    }


@app.post("/investigations/notes")
def add_investigation_note(request: InvestigationNoteRequest):

    note = request.note.strip()

    if not note:
        raise HTTPException(
            status_code=400,
            detail="Investigation note cannot be empty."
        )

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("PRAGMA foreign_keys = ON")

        cursor.execute(
            "SELECT case_id FROM investigations WHERE case_id = ?",
            (request.case_id,)
        )

        case = cursor.fetchone()

        if case is None:
            raise HTTPException(
                status_code=404,
                detail="Investigation case not found."
            )

        cursor.execute("""
            INSERT INTO investigation_notes (case_id, note)
            VALUES (?, ?)
        """, (request.case_id, note))

        note_id = cursor.lastrowid

    return {
        "message": "Investigation note added successfully.",
        "note_id": note_id,
        "case_id": request.case_id,
        "note": note
    }

@app.get("/investigations/{case_id}/notes")
def get_investigation_notes(case_id: int):

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT note_id, case_id, note
            FROM investigation_notes
            WHERE case_id = ?
            ORDER BY note_id
            """,
            (case_id,)
        )

        notes = cursor.fetchall()

    return {
        "case_id": case_id,
        "total_notes": len(notes),
        "notes": [
            {
                "note_id": note[0],
                "case_id": note[1],
                "note": note[2]
            }
            for note in notes
        ]
    }