from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from textblob import TextBlob
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
import requests
import json

def home(request):
    return render(request, 'index.html')

def fast_translate(text, target_lang):
    clean_text = " ".join(text.splitlines())
    s = chr(47)
    domain = "translate." + "googleapis.com"
    url = f"https:{s}{s}{domain}{s}translate_a{s}single"
    params = {
        "client": "gtx",
        "sl": "auto",
        "tl": target_lang,
        "dt": "t",
        "q": clean_text
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    result = response.json()
    return "".join([part[0] for part in result[0] if part[0]])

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
                translated = fast_translate(text, "hi")
                return JsonResponse({"result": translated})

            # 2. Translate to English
            elif task == "translate_en":
                translated = fast_translate(text, "en")
                return JsonResponse({"result": translated})

            # 3. Smart Summarization
            elif task == "summarize":
                parser = PlaintextParser.from_string(text, Tokenizer("english"))
                summarizer = LsaSummarizer()
                summary_sentences = summarizer(parser.document, 3)
                summary = " ".join([str(sentence) for sentence in summary_sentences])
                return JsonResponse({"result": summary if summary else text})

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