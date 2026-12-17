from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from textblob import TextBlob
from collections import Counter
import requests
import re
import json

def home(request):
    return render(request, 'index.html')

def fast_translate(text, lang_pair):
    clean_text = " ".join(text.splitlines())
    api_endpoint = "https://translated.net"
    params = {
        "q": clean_text[:490],
        "langpair": lang_pair
    }
    response = requests.get(api_endpoint, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data["responseData"]["translatedText"]

def smart_summarize(text, num_sentences=3):
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.strip()) if s.strip()]
    if len(sentences) <= num_sentences:
        return text

    stop_words = {"the", "is", "in", "and", "to", "of", "a", "for", "on", "with", "as", "by", "at", "an", "be", "this", "that", "it", "from", "or", "was", "were", "are", "he", "she", "they", "his", "her"}
    words = [w.lower() for w in re.findall(r'\b[a-zA-Z]+\b', text) if w.lower() not in stop_words]
    word_freq = Counter(words)

    scored = []
    for idx, sent in enumerate(sentences):
        sent_words = [w.lower() for w in re.findall(r'\b[a-zA-Z]+\b', sent)]
        score = sum(word_freq[w] for w in sent_words) / (len(sent_words) + 1)
        scored.append((score, idx, sent))

    top_sentences = sorted(sorted(scored, reverse=True)[:num_sentences], key=lambda x: x[1])
    return " ".join([s[2] for s in top_sentences])

@csrf_exempt
def analyze_text(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            text = data.get("text", "").strip()
            task = data.get("task", "")

            if not text:
                return JsonResponse({"result": "Please enter or speak some text first."})

            # 1. Translate to Hindi
            if task == "translate_hi":
                translated = fast_translate(text, "en|hi")
                return JsonResponse({"result": translated})

            # 2. Translate to English
            elif task == "translate_en":
                translated = fast_translate(text, "hi|en")
                return JsonResponse({"result": translated})

            # 3. Smart Summarization (Pure Python - No NLTK/Sumy needed)
            elif task == "summarize":
                summary = smart_summarize(text, 3)
                return JsonResponse({"result": summary})

            # 4. Deep Sentiment Analysis
            elif task == "sentiment":
                blob = TextBlob(text)
                polarity = blob.sentiment.polarity
                if polarity > 0.15:
                    mood = "Positive 😊"
                elif polarity < -0.15:
                    mood = "Negative 😔"
                else:
                    mood = "Neutral 😐"
                confidence = round(abs(polarity) * 100, 1)
                return JsonResponse({"result": f"Sentiment: {mood} | Polarity: {round(polarity, 2)} (Strength: {confidence}%)"})

        except Exception as e:
            return JsonResponse({"result": f"⚠️ Backend Error: {str(e)}"})

    return JsonResponse({"error": "Invalid request"}, status=400)