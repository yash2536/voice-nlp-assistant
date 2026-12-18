# 🎙️ Multilingual Voice-to-Text & NLP Assistant

An AI-powered web application built with **Django** that converts live speech into text and performs real-time **Language Translation**, **Smart Text Summarization**, and **Deep Sentiment Analysis** with Text-to-Speech output.

🔗 **Live Demo:** [RENDER_LINK_](https://voice-nlp-assistant.onrender.com)]

---

## ✨ Key Features

- **🎤 Multilingual Speech-to-Text:** Real-time voice recognition supporting English (`en-IN`, `en-US`) and Hindi (`hi-IN`) using the Web Speech API.
- **🌐 Instant Translation:** Seamless two-way translation between English and Hindi.
- **📝 Smart Text Summarization:** Extractive frequency-based NLP summarizer that condenses long paragraphs into key takeaways.
- **🎭 Deep Sentiment Analysis:** Evaluates emotional tone (`Positive 😊`, `Negative 😔`, `Neutral 😐`) along with polarity score and confidence percentage using `TextBlob`.
- **🔊 Listen & Copy Controls:** Built-in Text-to-Speech (`speechSynthesis`) playback, one-click clipboard copy, and live word/character counter.

---

## 🛠️ Tech Stack

- **Backend:** Python, Django, Gunicorn, WhiteNoise
- **NLP & AI:** TextBlob, Web Speech API, MyMemory Translation API
- **Frontend:** HTML5, CSS3 (Dark Mode UI), Vanilla JavaScript
- **Deployment:** Render Cloud

---

## 🚀 Run Locally

1. **Clone the repository:**
   ```bash
   git clone [YAHAN_GITHUB_REPO_LINK_PASTE_KAREIN]
   cd voice-nlp-assistant
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the Django server:**
   ```bash
   python manage.py runserver
   ```
   Open localhost port `8000` in your browser (Chrome or Edge recommended for Voice Recognition).
