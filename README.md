# Argument Strength Checker Chatbot

Rule-based (with an optional lightweight ML helper) argument strength analyzer. It evaluates a user-provided argument for weaknesses and logical fallacies, and then rewrites it into a stronger, clearer version.

## Features

- Scores argument strength from **0–10**
- Detects weaknesses such as:
  - Overgeneralization and extreme language
  - Missing evidence markers (e.g. "because", "therefore", "thus")
  - Lack of examples
  - Emotional manipulation
  - Weak or implied causal links
- Detects fallacies using rules and a tiny synthetic ML model:
  - Hasty Generalization / Overgeneralization
  - False Cause (Post hoc)
  - Slippery Slope
  - Ad Hominem
  - Strawman
  - Circular Reasoning
  - Appeal to Common Belief
  - Appeal to Emotion
- Produces an **improved argument** that keeps the core meaning while:
  - softening extremes and emotional language
  - adding evidence markers
  - suggesting examples and data

## Project Structure

- `system_prompt.md` – Full system prompt / specification.
- `argument_analyzer.py` – Core rule-based analyzer + improved-argument generator.
- `ml_fallacy_model.py` – Small TF–IDF + LogisticRegression helper for fallacy labels.
- `backend.py` – Flask API exposing `POST /analyze`.
- `frontend.html`, `frontend.css`, `frontend.js` – Web UI for interactive use.
- `generate_dataset.py` – Generates a markdown table dataset of arguments and analyses.

## Requirements

- Python 3.11+
- Recommended packages (install in your virtualenv):

```bash
pip install flask scikit-learn
```

## Running the Backend API

From the project folder:

```bash
cd d:\Projects\arguement_chatbot
python backend.py
```

This starts a Flask server on `http://localhost:5000` with:

- `GET /` → health text
- `POST /analyze` → JSON body `{ "argument": "..." }`, returns analysis JSON.

CORS headers are enabled so the static frontend can call this API.

## Using the Web Frontend

1. Start the backend (see above).
2. Open `frontend.html` in a browser (double-click or open via IDE).
3. Type or paste an argument, then click **"Analyze Argument"**.
4. The page shows:
   - Strength score + explanation
   - Detected weaknesses
   - Detected fallacies
   - Improved version of the argument

## CLI Usage

You can also run analysis directly from the command line:

```bash
cd d:\Projects\arguement_chatbot
python argument_analyzer.py "Everyone always lies in politics, so voting is pointless."
```

If no argument is passed as an argument, it will read from standard input.

## Generating a Reference Dataset (~200+ rows)

`generate_dataset.py` programmatically builds a variety of synthetic arguments (different topics and patterns) and passes them through the analyzer to create a markdown table.

Generate the dataset into `dataset.md`:

```bash
cd d:\Projects\arguement_chatbot
python generate_dataset.py > dataset.md
```

The table columns are:

- `original_argument`
- `weaknesses`
- `fallacies`
- `improved_argument`

You can adjust the templates and topics inside `generate_dataset.py` to customize the dataset.

## Git

Repository example (GitHub):

```bash
git clone https://github.com/Thejashree0308/argument_chatbot.git
cd argument_chatbot
```

Then follow the steps above to install dependencies and run the backend and frontend.
