from flask import Flask, render_template, request
import anthropic

app = Flask(__name__)
client = anthropic.Anthropic(api_key="Paste your API key here")

def generate_report(notes, format_type, tone, cycle_name):
    formats = {
        "bullets": "Convert into clean bullet points under three headings: Blockers, Progress, Next Steps.",
        "summary": "Write a concise leadership summary in short paragraphs. Professional tone.",
        "script": "Write a 2-minute spoken update script a PM would deliver to leadership."
    }

    tones = {
        "professional": "Use a formal, professional tone.",
        "casual": "Use a friendly, conversational tone.",
        "concise": "Be extremely concise. Every word must earn its place."
    }

    prompt = f"""
You are an expert project manager writing a status update for {cycle_name}.
{formats[format_type]}
{tones[tone]}

Here are the raw notes:
{notes}
"""

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    error = None
    form_data = {}

    if request.method == "POST":
        form_data = {
            "notes": request.form.get("notes", ""),
            "format_type": request.form.get("format_type", "bullets"),
            "tone": request.form.get("tone", "professional"),
            "cycle_name": request.form.get("cycle_name", "this cycle")
        }
        if not form_data["notes"].strip():
            error = "Please paste some notes before generating."
        else:
            try:
                report = generate_report(
                    form_data["notes"],
                    form_data["format_type"],
                    form_data["tone"],
                    form_data["cycle_name"]
                )
            except Exception as e:
                error = f"Something went wrong: {str(e)}"

    return render_template("index.html", report=report, error=error, form_data=form_data)

if __name__ == "__main__":
    app.run(debug=True)