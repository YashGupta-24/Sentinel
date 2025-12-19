from googleapiclient.discovery import build
import os

def fetch_youtube_comments(video_url, max_results=50):
    api_key = os.getenv("YOUTUBE_API_KEY")
    youtube = build('youtube', 'v3', developerKey=api_key)
    
    video_id = video_url.split("v=")[-1].split("&")[0]
    
    comments = []
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=max_results,
        textFormat="plainText"
    )
    
    try:
        response = request.execute()
        for item in response['items']:
            comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
            author = item['snippet']['topLevelComment']['snippet']['authorDisplayName']
            comments.append(f"{author}: {comment}")
            
        return "\n".join(comments)
    except Exception as e:
        return f"Error: {str(e)}"