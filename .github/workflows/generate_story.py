import os
import json
import urllib.request
from datetime import date

api_key = os.environ["GEMINI_API_KEY"]

prompt = """
Write one original Tamil horror story for NightmareXia YouTube.

Theme: Traditional Tamil village ghost stories mixed
with modern mysterious events.

Include:
1. Catchy Tamil title
2. Powerful opening hook
3. Short cinematic scenes
4. Suspenseful narration
5. Unexpected final twist

Language: Simple Tamil.
Duration target: 60 seconds.
Do not copy existing stories.
"""

url = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-2.5-flash:generateContent"
)

data = {
    "contents": [{
        "parts": [{"text": prompt}]
    }]
}

req = urllib.request.Request(
    url,
    data=json.dumps(data).encode(),
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }
)

with urllib.request.urlopen(req) as response:
    result = json.loads(response.read())

story = result["candidates"][0]["content"]["parts"][0]["text"]

with open("story.txt", "w", encoding="utf-8") as f:
    f.write(story)

print("Tamil horror story generated successfully!")
print(story)
