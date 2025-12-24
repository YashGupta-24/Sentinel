import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

def evaluate_batch(videos_data, user_context):
    """
    Input: A list of dictionaries [{'title': '...', 'url': '...', 'comments': '...'}, ...]
    Output: A single final verdict.
    """
    if not videos_data:
        return "❌ No video data to analyze."

    print(f"⚖️ Sentinel is analyzing {len(videos_data)} videos in parallel...")

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    # 1. Construct a massive prompt with ALL data
    # Gemini 1.5 Flash has 1M context, so this fits easily.
    full_context_data = ""
    for i, vid in enumerate(videos_data):
        full_context_data += f"""
        ==================================================
        🔴 CANDIDATE {i+1}
        TITLE: {vid['title']}
        URL: {vid['url']}
        RAW COMMENTS (Voice of the Community):
        {vid['comments'][:10000]} 
        ==================================================
        """

    prompt = f"""
    You are Sentinel, a Curator AI.
    
    **USER GOAL:** "{user_context}"
    
    **YOUR MISSION:**
    1. Read the comments for all {len(videos_data)} candidates below.
    2. Compare them against each other in real-time.
    3. Identify the SINGLE BEST video that helps the user achieve their goal.
    4. Discard videos that are outdated, have bad audio, or don't match the difficulty level.

    **CANDIDATE DATA POOL:**
    {full_context_data}

    **REQUIRED OUTPUT FORMAT:**
    🏆 **BEST CHOICE:** [Video Title]
    🔗 **URL:** [The Video URL]
    
    💡 **WHY THIS VIDEO?**
    [Compare it to the others. E.g. "While Candidate 1 was good, Candidate 2 is preferred because comments confirm it uses the latest 2024 syntax."]
    
    ⚠️ **WARNINGS:**
    [Any red flags from the comments, e.g. "Prerequisite knowledge required."]
    """

    # Resilience Logic (Same as before)
    model_cascade = ["gemini-2.0-flash-lite-preview-02-05", "gemini-flash-latest"]
    
    for model_id in model_cascade:
        try:
            response = client.models.generate_content(
                model=model_id, 
                contents=prompt
            )
            return response.text
        except Exception as e:
            continue

    return "❌ Error: AI Analysis failed."