import json
from flask import Flask, request, jsonify, render_template
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

with open("faqs.json") as f:
    faqs = json.load(f)

# every example question points to its answer
questions = [q for item in faqs for q in item["q"]]
answers = [item["a"] for item in faqs for q in item["q"]]

vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words=["is", "the", "what", "my"])
matrix = vectorizer.fit_transform(questions)


def get_reply(message):
    scores = cosine_similarity(vectorizer.transform([message.lower()]), matrix)[0]
    best = scores.argmax()
    if scores[best] < 0.3:
        return "Sorry, I didn't understand. Try asking about orders, delivery, returns or payment."
    return answers[best]


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    return jsonify(reply=get_reply(str(data.get("message", ""))))


if __name__ == "__main__":
    app.run()
