import httpx
import os
import sys

async def run(*args, **kwargs):
    update = kwargs.get("update")
    post_url = os.environ.get("POST_URL")
    if post_url:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(post_url, json=update.text) #TODO: make this real json
            if response.status_code == 200:
                await update.reply_text(response.text)
            else:
                print(f"Error: {response.status_code}", file=sys.stderr, flush=True)
