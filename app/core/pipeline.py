import whisper
from app.services.nlp_services import analyze_text

model = whisper.load_model("base")

def process_audio(file_path: str):
    """
    1. Transcribe the audio file using Whisper.
    2. Run NLP analysis (sentiment + keywords + escalation).
    """
    result = model.transcribe(file_path)
    text = result["text"]

    analysis = analyze_text(text)
    return {"transcript": text, "analysis": analysis}
