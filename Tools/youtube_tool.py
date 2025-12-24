from googleapiclient.discovery import build
import os

def search_videos(query, max_results=5):
    """
    Searches for videos matching the query.
    Returns a list of dictionaries: {'title', 'videoId', 'url', 'channel'}
    """
    api_key = os.getenv("YOUTUBE_API_KEY")
    youtube = build('youtube', 'v3', developerKey=api_key)
    
    print(f"🔍 Searching YouTube for: '{query}'...")
    
    try:
        # Search request (Cost: 100 Units)
        search_response = youtube.search().list(
            q=query,
            part="id,snippet",
            maxResults=max_results,
            type="video",
            order="relevance" # or 'viewCount'
        ).execute()

        videos = []
        for item in search_response.get("items", []):
            video_id = item["id"]["videoId"]
            title = item["snippet"]["title"]
            channel = item["snippet"]["channelTitle"]
            
            videos.append({
                "title": title,
                "videoId": video_id,
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "channel": channel
            })
            
        return videos

    except Exception as e:
        return f"Error searching videos: {str(e)}"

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