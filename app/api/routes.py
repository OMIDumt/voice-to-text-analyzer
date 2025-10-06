from fastapi import APIRouter, UploadFile, File
from app.core.pipeline import process_audio
import tempfile

router = APIRouter(prefix="/api/audio", tags=["Audio Analysis"])

@router.post("/analyze")
async def analyze_audio(file: UploadFile = File(...)):
    """
    Upload an audio file, get transcript + sentiment + keywords + escalation flag.
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    result = process_audio(tmp_path)
    return result
