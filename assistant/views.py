from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from deep_translator import GoogleTranslator, MyMemoryTranslator
from textblob import TextBlob
from collections import Counter
import re
import json

def home(request):
    return render(request, 'index.html')

def fast_translate(text, target_lang):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    output_lines = []
    for line in lines:
        translated = ""
        try:
            translated = GoogleTranslator(source='auto', target=target_lang).translate(line)
        except Exception:
            translated = ""
        
        if not translated:
            try:
                src = "english" if target_lang == "hi" else "hindi"
                tgt = "hindi" if target_lang == "hi" else "english"
                translated = MyMemoryTranslator(source=src, target=tgt).translate(line[:450])
            except Exception as e:
                translated = f"[Translation Error: {str(e)}]"
        
        output_lines.append(translated)
    return "\n".join(output_lines)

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