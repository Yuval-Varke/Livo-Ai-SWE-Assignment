# LivoAI RAG Assignment

## What this project is for

This project creates a small evaluation dataset for a RAG (Retrieval-Augmented Generation) system.

It does the following:
- Fetches transcripts from a few YouTube videos
- Combines transcript content
- Sends the combined transcript to Gemini with a prompt
- Generates 10 question-answer pairs for RAG evaluation
- Saves the output to `final_QAs.txt`

## Files

- `fetch_transcripts.py` - Main script
- `final_QAs.txt` - Generated QA output file
- `.env` - Stores your Gemini API key (you create this)

## How to run

### 1. Create and activate a virtual environment (optional but recommended)

```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 2. Install dependencies

```powershell
pip install youtube-transcript-api google-genai python-dotenv
```

### 3. Add your Gemini API key

Create a `.env` file in the project root with:

```env
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the script

```powershell
python .\fetch_transcripts.py
```

### 5. Check the result

After successful run, generated QA pairs are written to:

- `final_QAs.txt`
