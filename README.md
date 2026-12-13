## 🌐 Live Demo
**Try the live application here:** [https://pythonanywhere.com](https://pythonanywhere.com)
# 🎙️ Multilingual Voice-to-Text & NLP Studio

A full-stack **Django + NLP web application** that converts spoken Hindi and English audio into text in real time and performs instant Natural Language Processing tasks through a modern dark-themed interface.

## ✨ Key Features
- **Multilingual Speech-to-Text:** Real-time voice recognition supporting **English (`en-US`)** and **Hindi (`hi-IN`)** via the browser Web Speech API.
- **Sentiment Analysis:** Analyzes text emotion (**Positive, Negative, or Neutral**) with polarity scoring using `TextBlob`.
- **Bi-Directional Translation:** Seamless **Hindi ↔ English** translation powered by `deep-translator` with an automatic fallback engine.
- **Smart Text Summarization:** Extracts key sentences to condense long paragraphs quickly.
- **Keyword Extraction:** Identifies the top 5 most important keywords from any input text.
- **Interactive Output Tools:** Built-in **Text-to-Speech (`Listen`)**, one-click **Copy**, **Clear**, and live **Word/Character Counter**.

## 🛠️ Tech Stack
- **Backend:** Python, Django
- **NLP & Translation:** TextBlob, Deep-Translator
- **Frontend:** HTML5, Custom CSS3 (Glassmorphism UI), Vanilla JavaScript (Web Speech & SpeechSynthesis APIs)

## 🚀 How to Run Locally
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd voice-nlp-assistant
   ```
2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Start the Django development server:**
   ```bash
   python manage.py runserver
   ```
5. Open `http://127.0.0` in Google Chrome or Microsoft Edge.
6.
