# Voice-to-Text Customer Support Analyzer

Transcribe audio (Whisper), extract sentiment and keywords, and auto-escalate angry customers.

#Install FFmpeg and add it to your PATH

## Features
- Upload audio (WAV/MP3)
- Transcription (OpenAI Whisper - tiny.en by default)
- Sentiment analysis (transformers pipeline)
- Keyword extraction (YAKE)
- Escalation rules and SQLite storage

## Quickstart (local)
1. Clone:
   ```bash
   git clone https://github.com/yourname/voice-to-text-analyzer.git
   cd voice-to-text-analyzer
