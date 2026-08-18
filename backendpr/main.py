from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import time
from fastapi.responses import FileResponse
import os

from database import SessionLocal, engine
from model import Base
from logger_config import logger

from schemas import CodeRequest, DeleteHistoryRequest

from analyser import analyze_code
from debugger import debug_code
from regenerator import regenerate_code
from runner import run_python_code

from history import save_history, get_history, delete_history
from lang_detector import detect_language



# =========================
# FASTAPI APP INIT
# =========================

app = FastAPI(
    title="CodeFix API",
    version="1.0",
    description="AI-style Code Analyzer, Debugger & Regenerator"
)

# =========================
# CREATE DATABASE TABLES
# =========================
Base.metadata.create_all(bind=engine)

# =========================
# CORS
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# DB DEPENDENCY
# =========================

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return FileResponse(
        os.path.join(os.path.dirname(__file__), "index.html")
    )
# =========================
# HEALTH CHECK
# =========================

@app.get("/health")
def health():
    return {
        "status": "success",
        "message": "CodeFix backend is running"
    }


# =========================
# ANALYZE API
# =========================

@app.post("/analyze")
def analyze(request: CodeRequest, db: Session = Depends(get_db)):
    try:
        start = time.time()

        # Use selected language or auto detect
        language = request.language.lower()

        if language == "auto":
            language = detect_language(request.code)

        result = analyze_code(request.code, language)

        execution_time = f"{round(time.time() - start, 4)} sec"

        save_history(
            db=db,
            user_id=request.user_id,
            language=language,
            code=request.code,
            analysis=result.get("output"),
            
            status=result.get("status")
        )

        return {
            "status": "success",
            "language": language,
            "output": result.get("output"),
        
            "execution_time": execution_time
        }

    except Exception as e:
        logger.error(f"Analyze error: {str(e)}")
        return {
            "status": "error",
            "language": "unknown",
            "output": str(e)
        }
# =========================
# DEBUG API
# =========================

@app.post("/debug")
def debug(request: CodeRequest, db: Session = Depends(get_db)):
    try:
        start = time.time()

        language = request.language.lower()

        if language == "auto":
           language = detect_language(request.code)
        result = debug_code(request.code, language)

        execution_time = f"{round(time.time() - start, 4)} sec"

        save_history(
            db=db,
            user_id=request.user_id,
            language=language,
            code=request.code,
            debugging=result.get("output"),
            status=result.get("status")
        )

        return {
            "status": result.get("status"),
            "language": language,
            "output": result.get("output"),
            "execution_time": execution_time
        }

    except Exception as e:
        logger.error(f"Debug error: {str(e)}")
        return {
            "status": "error",
            "output": str(e)
        }


# =========================
# REGENERATE API
# =========================

@app.post("/regenerate")
def regenerate(request: CodeRequest, db: Session = Depends(get_db)):
    try:
        start = time.time()

        language = request.language.lower()

        if language == "auto":
           language = detect_language(request.code)
        result = regenerate_code(request.code, language)

        execution_time = f"{round(time.time() - start, 4)} sec"

        save_history(
            db=db,
            user_id=request.user_id,
            language=language,
            code=request.code,
            regenerated_code=result.get("output"),
            status=result.get("status")
        )

        return {
            "status": result.get("status"),
            "language": language,
            "output": result.get("output"),
            "execution_time": execution_time
        }

    except Exception as e:
        logger.error(f"Regenerate error: {str(e)}")
        return {
            "status": "error",
            "output": str(e)
        }


# =========================
# RUN CODE (PYTHON ONLY)
# =========================

@app.post("/run")
def run_code(request: CodeRequest):
    try:
        start = time.time()

        language = detect_language(request.code)

        if language != "python":
            return {
                "status": "error",
                "output": "Only Python execution is supported"
            }

        result = run_python_code(request.code)

        execution_time = f"{round(time.time() - start, 4)} sec"

        return {
            "status": result.get("status"),
            "output": result.get("output"),
            "execution_time": execution_time
        }

    except Exception as e:
        logger.error(f"Run error: {str(e)}")
        return {
            "status": "error",
            "output": str(e)
        }


# =========================
# HISTORY API
# =========================

@app.get("/history/{user_id}")
def history(user_id: str, db: Session = Depends(get_db)):
    try:
        records = get_history(db, user_id)

        return {
            "status": "success",
            "data": records
        }

    except Exception as e:
        logger.error(f"History error: {str(e)}")
        return {
            "status": "error",
            "message": str(e)
        }


# =========================
# DELETE HISTORY
# =========================

@app.post("/delete-history")
def delete_history_api(request: DeleteHistoryRequest, db: Session = Depends(get_db)):
    try:
        return delete_history(
    db,
    request.ids,
    request.user_id
)

    except Exception as e:
        logger.error(f"Delete history error: {str(e)}")
        return {
            "status": "error",
            "message": str(e)
        }