from fastapi import APIRouter, Header, HTTPException
from backend.database import cursor, conn
from backend.config import ADMIN_PASSWORD

admin_router = APIRouter(prefix="/admin")

def verify_admin(x_admin_password: str = Header(None)):
    if x_admin_password != ADMIN_PASSWORD:
        raise HTTPException(status_code=401, detail="Unauthorized")

@admin_router.post("/register/{voter_id}")
def register_voter(voter_id: str, x_admin_password: str = Header(None)):
    verify_admin(x_admin_password)
    cursor.execute(
        "INSERT OR IGNORE INTO voters (voter_id, vote_allowed, has_voted, gesture_verified) VALUES (?,0,0,0)",
        (voter_id,)
    )
    conn.commit()
    return {"status": "Voter registered"}

@admin_router.post("/allow-vote/{voter_id}")
def allow_vote(voter_id: str, x_admin_password: str = Header(None)):
    verify_admin(x_admin_password)
    cursor.execute(
        "UPDATE voters SET vote_allowed=1 WHERE voter_id=?",
        (voter_id,)
    )
    conn.commit()
    return {"status": "Vote allowed"}






