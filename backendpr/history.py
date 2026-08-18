from sqlalchemy.orm import Session

from model import CodeHistory
from logger_config import logger


# =========================
# SAVE HISTORY
# =========================

def save_history(
    db: Session,
    user_id: str,
    language: str,
    code: str,
    analysis: str = "",
    debugging: str = "",
    regenerated_code: str = "",
    status: str = "success",
    score: str = ""
):
    try:
        record = CodeHistory(
            user_id=user_id,
            language=language,
            code=code,
            analysis=analysis,
            debugging=debugging,
            regenerated_code=regenerated_code,
            status=status,
            score=score
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        logger.info(f"History saved for user_id={user_id}")

        return record

    except Exception as e:
        db.rollback()
        logger.error(f"Error saving history: {str(e)}")
        raise


# =========================
# GET HISTORY (FIXED)
# =========================

def get_history(db: Session, user_id: str):
    try:
        records = (
            db.query(CodeHistory)
            .filter(CodeHistory.user_id == user_id)
            .order_by(CodeHistory.id.desc())
            .all()
        )

        # ✅ FIX: convert SQLAlchemy objects to dict (IMPORTANT)
        return [
            {
                "id": r.id,
                "user_id": r.user_id,
                "language": r.language,
                "code": r.code,
                "analysis": r.analysis,
                "debugging": r.debugging,
                "regenerated_code": r.regenerated_code,
                "status": r.status,
                "score": r.score,
                "created_at": str(r.created_at)
            }
            for r in records
        ]

    except Exception as e:
        logger.error(f"Error fetching history: {str(e)}")
        return []


# =========================
# DELETE HISTORY
# =========================

# =========================
# DELETE HISTORY
# =========================

def delete_history(db: Session, ids: list, user_id: str):
    try:
        deleted_count = 0

        for record_id in ids:
            record = (
                db.query(CodeHistory)
                .filter(
                    CodeHistory.id == record_id,
                    CodeHistory.user_id == user_id
                )
                .first()
            )

            if record:
                db.delete(record)
                deleted_count += 1

        db.commit()

        logger.info(
            f"Deleted {deleted_count} history records for user_id={user_id}"
        )

        return {
            "status": "success",
            "deleted": deleted_count
        }

    except Exception as e:
        db.rollback()
        logger.error(f"Error deleting history: {str(e)}")

        return {
            "status": "error",
            "message": str(e)
        }