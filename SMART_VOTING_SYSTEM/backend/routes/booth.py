from fastapi import APIRouter, HTTPException
from backend.database import cursor, conn

booth_router = APIRouter()

@booth_router.get("/status/{voter_id}")
def status(voter_id: str):
    row = cursor.execute(
        "SELECT vote_allowed, has_voted FROM voters WHERE voter_id=?",
        (voter_id,)
    ).fetchone()

    if not row:
        raise HTTPException(404, "not found")

    return {
        "vote_allowed": bool(row[0]),
        "has_voted": bool(row[1])
    }

@booth_router.post("/vote/{voter_id}")
def vote(voter_id: str):
    row = cursor.execute(
        "SELECT vote_allowed, has_voted FROM voters WHERE voter_id=?",
        (voter_id,)
    ).fetchone()

    if not row:
        raise HTTPException(403, "blocked")

    if row[1]:
        raise HTTPException(403, "already voted")

    if not row[0]:
        raise HTTPException(403, "not allowed")

    cursor.execute(
        "UPDATE voters SET has_voted=1, vote_allowed=0 WHERE voter_id=?",
        (voter_id,)
    )
    conn.commit()

    return {"status": "voted"}
