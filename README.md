# Lullaby Generator 📖

An AI-powered lullaby generator that creates and translates children's lullabies using Google Gemini and LangChain.

## Features

- Generate custom lullabies on any topic
- Translate lullabies into any language
- Beautiful Streamlit web interface
- Powered by Google Gemini 2.0 Flash

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your Google Gemini API key:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

   You can get your API key from: https://makersuite.google.com/app/apikey

## Running the Application

```bash
streamlit run lullaby_gen.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage

1. Enter a topic for the lullaby (e.g., "stars", "ocean", "friendship")
2. Enter the language you want to translate the lullaby into (e.g., "Spanish", "French", "Hindi")
3. Click "Submit"
4. View both the English version and translated version of your lullaby!

## Requirements

- Python 3.8+
- Google Gemini API key

## Dependencies

- `python-dotenv` - Environment variable management
- `langchain` - LangChain framework
- `langchain-core` - Core LangChain components
- `langchain-google-genai` - Google Gemini integration
- `streamlit` - Web interface

## License

MIT
