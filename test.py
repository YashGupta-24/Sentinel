from Tools.youtube_tool import search_videos, fetch_youtube_comments
from Tools.ai_tool import evaluate_batch
import time

def find_best_tutorial(user_query):
    print(f"\n🚀 MISSION START: Finding the best resource for '{user_query}'")
    
    # 1. SEARCH
    candidates = search_videos(user_query, max_results=3) 
    if isinstance(candidates, str):
        print(candidates)
        return

    # 2. DATA HARVESTING (The Python Loop)
    harvested_data = []
    print("\n📡 HARVESTING COMMUNITY DATA...")
    
    for i, vid in enumerate(candidates):
        print(f"   [{i+1}/{len(candidates)}] Downloading comments for: {vid['title'][:40]}...")
        
        raw_comments = fetch_youtube_comments(vid['url'])
        
        if "Error" not in raw_comments and len(raw_comments) > 100:
            harvested_data.append({
                "title": vid['title'],
                "url": vid['url'],
                "comments": raw_comments 
            })
        else:
             print("      ⚠️ Skipping (Insufficient data)")
    
    # 3. SINGLE-SHOT ANALYSIS
    if harvested_data:
        print("\n🧠 SENDING DATA TO NEURAL CORE (ONE-SHOT BATCH)...")
        final_verdict = evaluate_batch(harvested_data, user_context=user_query)
        
        print("\n" + "█"*50)
        print(final_verdict)
        print("█"*50 + "\n")
    else:
        print("❌ Mission Failed: No data collected.")

if __name__ == "__main__":
    topic = input("🎯 What do you want to learn? (e.g. 'Spring Boot basics'): ")
    find_best_tutorial(topic)