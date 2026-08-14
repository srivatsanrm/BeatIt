import requests
import urllib.parse

def fetch_lyrics(title, artist=""):
    """
    Fetches lyrics from the public LRCLIB API.
    Returns a dictionary with plain lyrics and synced lyrics (for future use).
    """
    if not title:
        return {"error": "Lyrics could not be found for this song.\n\nTry editing the song title or artist name."}
        
    url = "https://lrclib.net/api/search?"
    
    params = {"track_name": title}
    if artist:
        params["artist_name"] = artist
        
    query_string = urllib.parse.urlencode(params)
    full_url = url + query_string
    
    try:
        # User-Agent is recommended for some public APIs
        headers = {"User-Agent": "BeatIt/1.0 (Music Analysis App)"}
        response = requests.get(full_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        results = response.json()
        if results and len(results) > 0:
            # The API returns a list of matches, we take the best one (the first)
            best_match = results[0]
            plain_lyrics = best_match.get("plainLyrics")
            synced_lyrics = best_match.get("syncedLyrics")
            
            if plain_lyrics:
                return {
                    "plainLyrics": plain_lyrics,
                    "syncedLyrics": synced_lyrics,  # Reserved for future features
                    "id": best_match.get("id"),
                    "trackName": best_match.get("trackName"),
                    "artistName": best_match.get("artistName")
                }
            else:
                return {"error": "Lyrics could not be found for this song.\n\nTry editing the song title or artist name."}
        else:
            return {"error": "Lyrics could not be found for this song.\n\nTry editing the song title or artist name."}
            
    except Exception as e:
        return {"error": "Lyrics could not be found for this song.\n\nTry editing the song title or artist name."}
