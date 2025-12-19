# Haiku Generator

## Overview
A Streamlit web application that generates haikus using OpenAI's GPT-5 model. Users can enter a topic and receive a beautifully crafted haiku following the traditional 5-7-5 syllable structure.

## Features
- Text input for topic entry
- Haiku generation using OpenAI API
- PostgreSQL database storage for all generated haikus
- Historical display of all previously generated haikus

## Tech Stack
- **Frontend**: Streamlit
- **Backend**: Python
- **AI**: OpenAI GPT-5
- **Database**: PostgreSQL (Replit built-in)

## Project Structure
- `app.py` - Main Streamlit application with UI and logic
- `.streamlit/config.toml` - Streamlit server configuration

## Database Schema
- **haikus** table:
  - `id` (SERIAL PRIMARY KEY)
  - `topic` (VARCHAR) - The topic used for generation
  - `haiku` (TEXT) - The generated haiku
  - `created_at` (TIMESTAMP) - When the haiku was created

## Environment Variables
- `OPENAI_API_KEY` - OpenAI API key for haiku generation
- `DATABASE_URL` - PostgreSQL connection string (auto-configured)

## Running the App
```bash
streamlit run app.py --server.port 5000
```
