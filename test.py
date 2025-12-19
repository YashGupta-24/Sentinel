from Tools.youtube_tool import fetch_youtube_comments
from Tools.ai_tool import analyze_comments

print("🛡️ INITIALIZING SENTINEL (GEMINI POWERED) 🛡️")

# 1. Pick a video
test_url = input("Paste a YouTube URL to test: ")
context = input("Enter the user's goal/context for analysis: ")

# 2. Test Fetching
print("\n--- STEP 1: FETCHING COMMENTS ---")
raw_data = fetch_youtube_comments(test_url, max_results=30)

if "Error" in raw_data:
    print(f"❌ FETCH FAILED: {raw_data}")
else:
    print(f"✅ Fetch Success. Data Length: {len(raw_data)} chars")
    
    # 3. Test AI
    print("\n--- STEP 2: GEMINI ANALYSIS ---")
    insight = analyze_comments(raw_data, context)
    print("\n" + "="*40)
    print(insight)
    print("="*40)