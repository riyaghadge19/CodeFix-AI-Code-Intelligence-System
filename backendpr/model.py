from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class CodeHistory(Base):
    __tablename__ = "code_history"

    id = Column(Integer, primary_key=True, index=True)

    # ✅ REQUIRED FOR YOUR USER-BASED HISTORY SYSTEM
    user_id = Column(String(100), index=True)

    language = Column(String(50))

    code = Column(Text)

    analysis = Column(Text)

    debugging = Column(Text)

    regenerated_code = Column(Text)

    status = Column(String(20), default="success")

    score = Column(String(10), default="")

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )