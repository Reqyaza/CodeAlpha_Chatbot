# FAQ Chatbot
Retrieval-based chatbot for a shop website. It compares your message with sample
questions using TF-IDF and cosine similarity, then returns the closest answer.

## Run
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## Deploy (for example on Render)
Build: `pip install -r requirements.txt`
Start: `gunicorn app:app`
