from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from textblob import TextBlob
from collections import Counter
from urllib.parse import quote
import requests
import re
import json

def home(request):
    return render(request, 'index.html')

def fast_translate(text, target_lang):
    clean_text = " ".join(text.splitlines()).strip()
    source_lang = "en" if target_lang == "hi" else "hi"

    # 1. Primary: Lingva Public Mirror (No API key, works reliably on Render)
    mirrors = ["lingva.ml", "https://thedaviddelta.com", "translate.plausibility.cloud"]
    for host in mirrors:
        try:
            url = f"https://{host}/api/v1/{source_lang}/{target_lang}/{quote(clean_text)}"
            res = requests.get(url, timeout=8)
            if res.status_code == 200:
                translated = res.json().get("translation", "")
                if translated:
                    return translated
        except Exception:
            continue

    # 2. Backup: MyMemory API
    try:
        pair = f"{source_lang}|{target_lang}"
        r = requests.get(
            "https://translated.net",
            params={"q": clean_text[:490], "langpair": pair},
            timeout=8
        )
        if r.status_code == 200:
            translated = r.json().get("responseData", {}).get("translatedText", "")
            if translated and "MYMEMORY WARNING" not in translated.upper():
                return translated
    except Exception:
        pass

    return "Translation service temporarily busy. Please try again in a few seconds."

def smart_summarize(text, num_sentences=3):
    sentences = [s.strip() for s in re.split(r'(?<=[.!?।])\s+', text.strip()) if s.strip()]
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

            if task == "translate_hi":
                return JsonResponse({"result": fast_translate(text, "hi")})

            elif task == "translate_en":
                return JsonResponse({"result": fast_translate(text, "en")})

            elif task == "summarize":
                return JsonResponse({"result": smart_summarize(text, 3)})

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

            return JsonResponse({"result": f"Unknown task selected: {task}"})

        except Exception as e:
            return JsonResponse({"result": f"⚠️ Backend Error: {str(e)}"})

    return JsonResponse({"error": "Invalid request"}, status=400)