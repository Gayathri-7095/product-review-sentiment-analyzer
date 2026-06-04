# Product Review Sentiment Analyzer

A Generative AI-powered web application that analyzes product reviews and provides:

- Sentiment Classification (Positive, Negative, Mixed)
- Sentiment Score
- Key Insights
- Review Summary

## Tech Stack

- Python
- Streamlit
- LangChain
- Groq LLM
- Pydantic

## Project Structure

```text
├── main.py
├── model.py
├── prompt.py
├── parser.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository

```bash
git clone <repository-url>
cd product-review-sentiment-analyzer
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Add your Groq API key in `.env`

```env
GROQ_API_KEY=your_api_key
```

4. Run the application

```bash
streamlit run main.py
```

## Sample Input

```text
Amazing product! The quality is excellent and delivery was very fast.
```

## Features

- Structured JSON Output
- Input Validation
- Error Handling
- User-Friendly Streamlit Interface

## Future Improvements

- Multi-language Support
- CSV Upload
- Sentiment Dashboard
- Batch Review Analysis

## Author

Gayathri Polepalli
