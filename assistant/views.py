import re
from collections import Counter
from django.shortcuts import render
from deep_translator import GoogleTranslator, MyMemoryTranslator
from textblob import TextBlob

STOPWORDS = {
    "the", "is", "in", "and", "to", "of", "a", "for", "on", "with", "as", "by",
    "this", "that", "it", "are", "was", "were", "be", "have", "has", "had",
    "at", "from", "or", "an", "but", "not", "what", "all", "when", "we", "can",
    "my", "your", "their", "our", "me", "you", "he", "she", "they", "i", "am"
}

def smart_translate(text, target_lang):
    try:
        return GoogleTranslator(source="auto", target=target_lang).translate(text)
    except Exception:
        has_hindi = any('\u0900' <= ch <= '\u097F' for ch in text)
        source_lang = "hi-IN" if has_hindi else "en-US"
        target_code = "hi-IN" if target_lang == "hi" else "en-US"
        if source_lang == target_code:
            return text
        return MyMemoryTranslator(source=source_lang, target=target_code).translate(text)

def home(request):
    result = ""
    input_text = ""
    selected_task = "sentiment"

    if request.method == "POST":
        input_text = request.POST.get("input_text", "").strip()
        selected_task = request.POST.get("task", "sentiment")

        if input_text:
            try:
                if selected_task == "sentiment":
                    translated = smart_translate(input_text, "en")
                    polarity = TextBlob(translated).sentiment.polarity
                    if polarity > 0.1:
                        result = f"Positive 😊 (Score: {round(polarity, 2)})"
                    elif polarity < -0.1:
                        result = f"Negative 😞 (Score: {round(polarity, 2)})"
                    else:
                        result = f"Neutral 😐 (Score: {round(polarity, 2)})"

                elif selected_task == "to_hindi":
                    result = smart_translate(input_text, "hi")

                elif selected_task == "to_english":
                    result = smart_translate(input_text, "en")

                elif selected_task == "summarize":
                    sentences = [s.strip() for s in input_text.split(".") if s.strip()]
                    if len(sentences) > 2:
                        result = ". ".join(sentences[:2]) + "."
                    else:
                        result = input_text

                elif selected_task == "keywords":
                    translated = smart_translate(input_text, "en")
                    words = re.findall(r'\b[a-zA-Z]{3,}\b', translated.lower())
                    filtered = [w for w in words if w not in STOPWORDS]
                    top_words = [word.capitalize() for word, _ in Counter(filtered).most_common(5)]
                    result = "Top Keywords: " + (", ".join(top_words) if top_words else "No major keywords found.")

            except Exception as e:
                result = f"Error: {str(e)}"

    return render(request, "index.html", {
        "result": result,
        "input_text": input_text,
        "selected_task": selected_task,
    })