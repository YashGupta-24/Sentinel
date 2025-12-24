from uagents import Agent, Context, Model
from uagents.setup import fund_agent_if_low
from Tools.youtube_tool import fetch_youtube_comments
from Tools.ai_tool import analyze_comments, evaluate_batch

sentinel=Agent(name="Sentinel", seed="I am sentinel agent", port=8080, endpoint="http://localhost:8080/submit")

fund_agent_if_low(sentinel.wallet.address()) #type:ignore

class Message(Model):
    test_url:str
    context:str

async def fetch_comments(test_url: str):
    print("\n--- STEP 1: FETCHING COMMENTS ---")
    raw_data = fetch_youtube_comments(test_url, max_results=30)

    if "Error" in raw_data:
        return f"❌ FETCH FAILED: {raw_data}"
    else:
        return f"✅ Fetch Success. Data Length: {len(raw_data)} chars"

async def ai_analysis(raw_data, context):
    print("\n--- STEP 2: GEMINI ANALYSIS ---")
    insight = analyze_comments(raw_data, context)
    # print("\n" + "="*40)
    return insight
    # print("="*40)

@sentinel.on_event("startup")
async def on_start(ctx: Context):
    test_url = input("Paste a YouTube URL to test: ")
    context = input("Enter the user's goal/context for analysis: ")
    raw_data = await fetch_comments(test_url=test_url)
    result = await ai_analysis(raw_data=raw_data, context=context)
    ctx.logger.info(result)

@sentinel.on_message(model=Message)
async def handle_message(ctx:Context):
    return True