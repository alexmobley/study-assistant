# AI-Powered Study Assistant

A Python CLI app that uses the OpenAI API to transform your notes into
study materials — summaries, key topic breakdowns, and quiz questions.

## Features
- Accepts notes as pasted text or uploaded .txt / .pdf files
- Generates a concise 3-5 sentence summary
- Identifies the 5 most important concepts with explanations
- Creates 5 multiple choice quiz questions with answers

## Tech Stack
Python • OpenAI API • pypdf • Prompt Engineering • dotenv

## How to Run
1. pip install -r requirements.txt
2. Add your OpenAI API key to a .env file as OPENAI_API_KEY=your-key
3. python assistant.py

## Prompt Engineering
Each feature uses a distinct system prompt tuned to produce consistent,
structured output — separating summarization, topic extraction, and
question generation into focused API calls.