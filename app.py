from flask import Flask, render_template, request
import re

app = Flask(__name__)

suspicious_keywords = [
    "login", "secure", "bank",
    "verify", "free"
]

shorteners = [
    "bit.ly",
    "tinyurl.com"
]

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    reasons = []

    if request.method == "POST":

        url = request.form["url"]
        score = 0

        # Check suspicious keywords
        for word in suspicious_keywords:
            if word in url.lower():
                score += 20
                reasons.append(f"Suspicious keyword: {word}")

        # Check shortened URLs
        for short in shorteners:
            if short in url:
                score += 30
                reasons.append("Shortened URL detected")

        # Count numbers
        numbers = len(re.findall(r'\d', url))

        if numbers > 2:
            score += 20
            reasons.append("Too many numbers")

        # Suspicious domain
        if url.endswith(".xyz"):
            score += 20
            reasons.append("Suspicious domain")

        # Final result
        if score >= 40:
            result = "⚠ Suspicious URL"
        else:
            result = "✅ Safe URL"

    return render_template(
        "index.html",
        result=result,
        reasons=reasons
    )

if __name__ == "__main__":
    app.run(debug=True)