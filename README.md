# AI Project Status Report Generator

A Flask web app that turns raw project notes into polished, leadership-ready status reports using the Claude API.

## Features

- Paste raw notes and generate a structured report instantly
- Three output formats: bullet points, leadership summary, or spoken script
- Three tone options: professional, casual, or concise
- Named cycle/sprint support (e.g. "Cycle 4 · April 1–14")
- Copy-to-clipboard button on generated output

## Requirements

- Python 3.8+
- Anthropic API key

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/sattenapalliakhilesh/ai-project-status-report.git
   cd ai-project-status-report
   ```

2. Install dependencies:
   ```bash
   pip install flask anthropic
   ```

3. Set your API key in `app.py`:
   ```python
   client = anthropic.Anthropic(api_key="your-api-key-here")
   ```

4. Run the app:
   ```bash
   python app.py
   ```

5. Open `http://localhost:5000` in your browser.

## Usage

1. Enter a cycle or project name (e.g. "Sprint 12")
2. Paste your raw notes into the text area
3. Choose an output format and tone
4. Click **Generate report**

## Project Structure

```
.
├── app.py            # Flask app and Claude API integration
└── templates/
    └── index.html    # Frontend UI
```

## Tech Stack

- [Flask](https://flask.palletsprojects.com/) — web framework
- [Anthropic Claude API](https://www.anthropic.com/) — report generation (claude-opus-4-5)
