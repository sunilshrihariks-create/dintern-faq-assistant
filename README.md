# Campus FAQ Assistant

A rule-based campus FAQ chatbot built using Python, JSON and Streamlit.

## Features

- 20 campus FAQ question-answer pairs.
- JSON-based knowledge base.
- Text normalization.
- Keyword matching and similarity matching.
- Helpful fallback for unknown questions.
- Interactive Streamlit chat interface.
- Automated testing using pytest.

## Technologies

- Python
- JSON
- Streamlit
- Regex
- Difflib
- Pytest

## Requirements

- Python 3.10 or later
- pip

## Installation

Create a virtual environment:

```bash
py -m venv venv
```

Activate it on Windows:

```powershell
.env\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

```bash
streamlit run app.py
```

## Run tests

```bash
pytest -v
```

## Dataset

The project uses a locally created synthetic campus FAQ dataset stored in faq_data.json. No private data or paid API is used.

## Limitations

- The chatbot only answers questions covered by its FAQ dataset.
- Similarity matching may occasionally select an incorrect answer.
- It does not understand conversation context.
- Sample answers should be updated to reflect the institution's official policies.
