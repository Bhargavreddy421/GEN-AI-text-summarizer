from flask import Flask, render_template, request, session, redirect, url_for, flash
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lex_rank import LexRankSummarizer  # works better for short text
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

app = Flask(__name__)
app.secret_key = "my_super_secret_key_123"

LANGUAGE = "english"

@app.route("/", methods=["GET", "POST"])
def index():
    if "history" not in session:
        session["history"] = []

    summary = ""
    text_input = ""

    if request.method == "POST":
        text_input = request.form["text"]

        if not text_input.strip():
            flash("Please enter some text.", "warning")
            return render_template("index.html", summary=summary, text_input=text_input)

        try:
            # Setup parser and summarizer
            parser = PlaintextParser.from_string(text_input, Tokenizer(LANGUAGE))
            stemmer = Stemmer(LANGUAGE)
            summarizer = LexRankSummarizer(stemmer)
            summarizer.stop_words = get_stop_words(LANGUAGE)

            # Generate summary (6 sentences)
            sentences = summarizer(parser.document, sentences_count=6)
            summary = " ".join(str(s) for s in sentences)

            # Fallback: if text too short, return full text
            if not summary:
                summary = text_input

            # Save to history
            history = session["history"]
            history.insert(0, {"original": text_input, "summary": summary})
            session["history"] = history[:5]

        except Exception as e:
            print("FULL ERROR:", e)
            flash("Summarization failed. Check terminal.", "danger")

    return render_template("index.html", summary=summary, text_input=text_input)

@app.route("/history")
def history():
    return render_template("history.html", history=session.get("history", []))

@app.route("/clear-history")
def clear_history():
    session["history"] = []
    flash("History cleared.", "success")
    return redirect(url_for("history"))

if __name__ == "__main__":
    app.run(debug=True)