# fashion-ai-app
# Fashion Garment Classification & Inspiration App

A lightweight Streamlit application that helps fashion designers organize, search and annotate inspiration images using AI-generated fashion metadata.

## Features

- Upload garment images
- AI-powered garment classification
- Structured fashion metadata extraction
- Search across descriptions and annotations
- Dynamic filtering
- Designer notes and tags
- SQLite storage

## Tech Stack

- Streamlit
- OpenAI GPT-4o Mini
- SQLite
- Python

## Setup

```bash
git clone <repo-url>
cd fashion-ai-app

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create `.env`

```env
OPENAI_API_KEY=your_api_key
```

Run:

```bash
streamlit run app.py
```

## Project Structure

```text
fashion-ai-app/
├── app.py
├── classifier.py
├── db.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
└── uploads/
```

## Future Improvements

- Semantic search
- Similar image search
- Cloud storage
- User authentication
- Fashion trend analytics

## Author

Sangram Thakur