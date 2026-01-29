import requests
import webbrowser
import urllib.parse

def open_web_search(query):
    encoded = urllib.parse.quote_plus(query)
    url = f"https://duckduckgo.com/?q={encoded}"
    webbrowser.open(url)
    return f"🌐 Opened browser search for: {query}"

def fetch_url(url):
    try:
        response = requests.get(url, timeout=10)
        return response.text
    except Exception as e:
        return str(e)
