from youtube_transcript_api import YouTubeTranscriptApi
from google import genai
import os
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")


client = genai.Client(api_key=API_KEY)


videos = {
    "3Blue1Brown_NN": "aircAruvnKk",
    "3Blue1Brown_Transformers": "wjZofJX0v4M",
    "CampusX_DL": "fHF22Wxuyw4",
    "CodeWithHarry_DL": "C6YtPJxNULA"
}


def format_time(seconds):
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{minutes}:{secs:02d}"


def get_transcript(video_id):
    try:
        api = YouTubeTranscriptApi()
        # transcript = api.fetch(video_id, languages=['en'])
        transcript = api.fetch(video_id, languages=['en', 'hi'])

        text = ""
        for entry in transcript:
            time = format_time(entry.start)
            text += f"{time}: {entry.text}\n"

        return text[:12000]

    except Exception as e:
        print(f"Error fetching transcript: {e}")
        return ""


PROMPT_TEMPLATE = """
You are designing an evaluation dataset for a Retrieval-Augmented Generation (RAG) system.

Your task is to generate exactly 10 high-quality question-answer pairs from the transcript below.
These QA pairs will be used to evaluate how well a RAG system retrieves and synthesizes information.

OUTPUT FORMAT RULES:
- Output must be plain text only
- Do NOT use markdown formatting (no **, *, -, or bullet symbols)
- Do NOT use bold or italics
- Use simple, clean structure

STRICT REQUIREMENTS:

1. Questions must:
- Require reasoning and explanation (not simple definitions)
- Focus on "why", "how", "difference", or "what happens if"
- Not be answerable from a single sentence
- Reflect realistic user queries
- Require combining information from multiple parts of the transcript

2. Answers must:
- Be clear, complete, and self-contained
- Include reasoning or explanation, not just facts
- Be written in clean English (even if transcript is Hindi/Hinglish)
- Not copy text directly from the transcript
- Capture the full context needed to answer the question

3. Source must:
- Include video name
- Include approximate timestamp in mm:ss format
- Point to the most relevant section(s)

4. RAG Evaluation Focus:
Each QA pair should be designed such that:
- A weak retrieval system (retrieving only one sentence or fragment) would fail
- A strong retrieval system must gather multiple relevant parts to answer correctly
- Missing context should lead to incomplete or incorrect answers

5. Ensure diversity:
- Cover different concepts across the transcript
- Avoid repeating the same idea in different wording
- Include a mix of conceptual, comparative, and reasoning-based questions

6. Avoid:
- Basic definition questions
- Questions answerable by a single line
- Generic or shallow answers
- Redundant or overlapping questions

OUTPUT FORMAT:

QA Pairs:

Q1:
Question:
Answer:
Source:

Q2:
Question:
Answer:
Source:

...

Q10:
Question:
Answer:
Source:

TRANSCRIPT:
"""


combined_transcript = ""

for name, vid in videos.items():
    print(f"Fetching: {name}")
    transcript = get_transcript(vid)

    if transcript:
        combined_transcript += f"\n\n=== {name} ===\n{transcript}"


final_prompt = PROMPT_TEMPLATE + combined_transcript


response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=final_prompt
)


with open("final_QAs.txt", "w", encoding="utf-8") as f:
    f.write(response.text)

    print("Done! Check final_QAs.txt")