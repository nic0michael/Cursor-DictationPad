import logging
import os
import tempfile
from contextlib import asynccontextmanager

from faster_whisper import WhisperModel
from fastapi import Depends, FastAPI, File, Form, HTTPException, UploadFile, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

_WHISPER_MODEL = os.getenv("WHISPER_MODEL", "tiny")
logger = logging.getLogger("uvicorn.error")

_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_FRONTEND = os.path.join(_PROJECT_ROOT, "frontend", "index.html")

from .auth import create_token, get_current_user, hash_password, require_admin, verify_password
from .database import Base, engine, get_db
from .models import User
from .schemas import LoginRequest, Token, UserCreate, UserOut, UserUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables and seed the admin user on first run
    Base.metadata.create_all(bind=engine)
    db = next(get_db())
    try:
        if not db.query(User).filter(User.username == "admin").first():
            db.add(User(
                username="admin",
                hashed_password=hash_password("admin"),
                role="ADMINISTRATOR",
            ))
            db.commit()
    finally:
        db.close()
    # Load Whisper once — reused for every request
    app.state.whisper = WhisperModel(_WHISPER_MODEL, device="cpu", compute_type="int8")
    yield


app = FastAPI(
    title="DictationPad Auth API",
    description="Authentication and user management. Swagger UI: http://localhost:8000/docs",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Frontend ─────────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def frontend():
    with open(_FRONTEND, encoding="utf-8") as f:
        return f.read()


# ── Dictation ────────────────────────────────────────────────────────────────

@app.post("/transcribe", tags=["Dictation"])
async def transcribe(
    file: UploadFile = File(...),
    language: str = Form("en"),
    current_user: User = Depends(get_current_user),
):
    """Transcribe an audio recording using Whisper. Accepts webm / ogg / wav."""
    audio_bytes = await file.read()
    if not audio_bytes:
        raise HTTPException(status_code=400, detail="Empty audio file received")

    ext = os.path.splitext(file.filename or "")[1] or ".webm"
    logger.info("[transcribe] user=%s lang=%s file=%s size=%d bytes", current_user.username, language, file.filename, len(audio_bytes))

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name

        segments, info = app.state.whisper.transcribe(
            tmp_path,
            language=language,
            beam_size=5,
            temperature=0,
            condition_on_previous_text=False,
            no_speech_threshold=0.6,
            log_prob_threshold=-1.0,
            compression_ratio_threshold=2.4,
        )
        # Only keep segments where Whisper is confident speech was present
        kept = [seg.text.strip() for seg in segments if seg.no_speech_prob < 0.6]
        text = " ".join(kept)
        logger.info("[transcribe] OK language=%s segments=%d text=%r", info.language, len(kept), text)
        return {"text": text}

    except Exception as exc:
        logger.error("[transcribe] CRASHED — caught and recovered: %s: %s", type(exc).__name__, exc, exc_info=True)
        raise HTTPException(status_code=500, detail=f"Transcription error: {type(exc).__name__}: {exc}")

    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.unlink(tmp_path)
            except Exception:
                pass


# ── Auth ─────────────────────────────────────────────────────────────────────

@app.post("/auth/login", response_model=Token, tags=["Auth"])
def login(body: LoginRequest, db: Session = Depends(get_db)):
    """Login with username and password — returns a Bearer token."""
    user = db.query(User).filter(User.username == body.username).first()
    if not user or not verify_password(body.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return Token(access_token=create_token(user.username, user.role))


# ── Users (ADMINISTRATOR only) ────────────────────────────────────────────────

@app.get("/users", response_model=list[UserOut], tags=["Users"])
def list_users(db: Session = Depends(get_db), _: User = Depends(require_admin)):
    """List all users."""
    return db.query(User).all()


@app.post("/users", response_model=UserOut, status_code=201, tags=["Users"])
def create_user(body: UserCreate, db: Session = Depends(get_db), _: User = Depends(require_admin)):
    """Create a new user with role ADMINISTRATOR or USER."""
    if db.query(User).filter(User.username == body.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")
    user = User(username=body.username, hashed_password=hash_password(body.password), role=body.role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.put("/users/{user_id}", response_model=UserOut, tags=["Users"])
def edit_user(user_id: int, body: UserUpdate, db: Session = Depends(get_db), _: User = Depends(require_admin)):
    """Edit username, password, or role of any user."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if body.username is not None:
        user.username = body.username
    if body.password is not None:
        user.hashed_password = hash_password(body.password)
    if body.role is not None:
        user.role = body.role
    db.commit()
    db.refresh(user)
    return user


@app.delete("/users/{user_id}", status_code=204, tags=["Users"])
def delete_user(user_id: int, db: Session = Depends(get_db), _: User = Depends(require_admin)):
    """Delete a user. The built-in admin account cannot be deleted."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.username == "admin":
        raise HTTPException(status_code=400, detail="The admin user cannot be deleted")
    db.delete(user)
    db.commit()
