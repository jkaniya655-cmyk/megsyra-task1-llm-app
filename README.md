# AI Knowledge Assistant

A simple chat app that answers intern questions in plain English. It uses the Google Gemini API and a Streamlit web page.

Built for MEGSYRA Solutions internship, Task 1 (LLM-powered application with structured prompting and API integration) and project 26T-M2-AIML-P01.

## What it does

- Lets you type a question in a chat box.
- Sends your question, plus the earlier messages, to the Gemini API.
- Uses a system prompt with clear rules: simple English, a direct answer first, up to 5 bullet points, and no invented facts.
- Shows the answer in the chat and keeps the conversation history.
- Shows a friendly error if the API key is missing or the request fails.

## Project structure

```
ai-knowledge-assistant/
  task1_llm_app/app.py     the Streamlit app
  task1-ss/                screenshots of the working app
  .streamlit/config.toml   Streamlit settings
  env-example              template for your .env file
  requirements.txt         Python packages
  .gitignore               keeps .env out of Git
```

## How to install

1. Install Python 3.10 or newer.
2. Open Command Prompt in the project folder.
3. Install the packages:

```
pip install -r requirements.txt
```

4. Get a free Gemini API key from Google AI Studio.
5. Make a file named `.env` in the project folder (copy `env-example`) and add:

```
GEMINI_API_KEY=your_key_here
```

Never upload `.env` to GitHub. It is already listed in `.gitignore`.

## How to run

```
streamlit run task1_llm_app/app.py
```

The app opens in your browser. Type a question and press Enter.

## Prompt design

The system prompt in `app.py` sets the assistant's role and rules:

1. Answer in simple English.
2. Start with a direct answer, then give up to 5 bullet points.
3. If it does not know, say so. Never invent dates, links or policies.

## Screenshots

See the `task1-ss` folder.
