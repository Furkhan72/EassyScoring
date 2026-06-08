
from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

essay_history = []

def readability_score(words, sentences):
    if sentences == 0:
        return 0
    return round((words / sentences) * 1.5, 2)

def analyze_text(text):
    words = text.split()
    word_count = len(words)

    sentences = max(1, len(re.findall(r'[.!?]', text)))
    avg_sentence = round(word_count / sentences, 2)

    readability = readability_score(word_count, sentences)

    score = min(10, round(
        (word_count / 20) +
        (avg_sentence / 10) +
        (readability / 20)
    ))

    feedback = "Good structure and vocabulary."

    if word_count < 100:
        feedback = "Essay is too short. Add more content and examples."
    elif readability < 10:
        feedback = "Improve sentence structure for better readability."
    elif score >= 8:
        feedback = "Excellent essay with strong readability and analytics."

    return {
        "score": score,
        "words": word_count,
        "avg_sentence": avg_sentence,
        "readability": readability,
        "feedback": feedback
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    essay = request.json.get("essay", "")

    result = analyze_text(essay)

    essay_history.append({
        "essay": essay[:120] + "...",
        "score": result["score"],
        "words": result["words"],
        "feedback": result["feedback"]
    })

    return jsonify(result)

@app.route("/history")
def history():
    return jsonify(essay_history[::-1])

if __name__ == "__main__":
    app.run(debug=True)
