# Customer-Call-Analysis
# 📞 Customer Call Analysis System

This project converts customer service conversations into structured transcripts for analysis.

It supports two modes:

1. Audio Call Transcription (using Deepgram API)
2. Human Text Transcript Formatting (no API required)

---

## 🧠 Features

- Speech-to-Text transcription
- Speaker identification
- Timestamp generation
- Multi-file processing
- Structured conversation output
- Works with `.m4a`, `.wav`, `.mp3`, and `.txt`

---

## 📁 Project Structure

Customer-Call-Analysis/
│
├── Audio files/ # Input audio recordings
├── human_text/ # Input text transcripts
│
├── transcription/
│ ├── deepgram_processor.py
│ ├── human_text_processor.py
│ └── outputs/
│
├── .env
├── requirements.txt
└── README.md
