# Haiku Generator

## Overview
A Streamlit web application that generates haikus using OpenAI's GPT-4o model. Users can enter a topic and generate a traditional 5-7-5 syllable haiku, which is saved to a PostgreSQL database for later viewing.

## Features
- Text input for entering a haiku topic
- Generate button that calls OpenAI API to create a haiku
- PostgreSQL database storage for all generated haikus
- Display of previously generated haikus with topics and timestamps

## Technical Stack
- **Frontend**: Streamlit (port 5000)
- **AI**: OpenAI GPT-4o model
- **Database**: PostgreSQL (Replit built-in)
- **Language**: Python 3.11

## Database Schema
```sql
CREATE TABLE haikus (
    id SERIAL PRIMARY KEY,
    topic VARCHAR(255) NOT NULL,
    haiku TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Environment Variables
- `OPENAI_API_KEY` - Required for haiku generation
- `DATABASE_URL` - PostgreSQL connection string (auto-configured)

## Running the App
```
streamlit run app.py --server.port 5000
```
