import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

def analyze_comments(comments_text, user_context="General audience looking for quality content."):
    if not comments_text or "Error" in comments_text:
        return "Analysis Aborted: No valid comments to process."

    print("🧠 Sending data to Neural Core (Gemini 2.0 Flash)...")

    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        
        model_id = "gemini-flash-latest" 

        prompt = f"""
        You are Sentinel, a personalized content curator.
        
        User's Goal/Context: "{user_context}"
        
        Task: Analyze the following YouTube comments to determine if this video is 'worth watching' for the user's specific goal. 
        Use the comments to infer the video's content quality, difficulty level, and hidden prerequisites.

        Source Material (Comments):
        {comments_text[:15000]} 

        Required Output Format:
        1. 🎯 Verdict: [YES / NO / MAYBE] - Is it worth watching for this specific context?
        NOTE: Only answer the below points if the user's goal/context is not of quality checking.
        2. 🚦 Prerequisites/Difficulty: Do comments mention if it's too fast, too basic, or requires prior knowledge?
        3. 💎 Hidden Gems: specific timestamps or topics comments praise that align with the user's goal.
        4. ⚠️ Warnings: "Audio is bad", "Outdated code", "Skipped the basics", etc.
        """

        response = client.models.generate_content(
            model=model_id, 
            contents=prompt
        )
        
        return response.text

    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg:
            return f"Error in AI analysis: {error_msg}"
        return "⚠️ Quota Exceeded. Wait 60s or try switching model_id to 'gemini-2.0-flash-lite'"