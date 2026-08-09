import httpx
import sys
import os

async def run(prompt: dict, update, context):
    """
    Commodore plugin to make an HTTP POST request.
    The URL is read from the 'post_url' key in prompts.yaml.
    """
    # Get the target URL from the command's YAML configuration block (fallback to env var if needed)
    post_url = prompt.get("post_url") or os.environ.get("POST_URL")
    
    if not post_url:
        print("Error: No 'post_url' provided in the prompts.yaml configuration for this command.", file=sys.stderr, flush=True)
        return

    # Extract useful information from the update to send in the JSON payload
    payload = {
        "user_id": update.effective_user.id if update.effective_user else None,
        "username": update.effective_user.username if update.effective_user else None,
        "text": update.message.text if update.message else None,
        "command_key": prompt.get("key")
    }

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            # Send proper JSON payload
            response = await client.post(post_url, json=payload)
            
            if response.status_code == 200:
                # If the API returns text, send it back to the user
                if response.text and update.message:
                    await update.message.reply_text(response.text)
            else:
                print(f"Error HTTP {response.status_code}: {response.text}", file=sys.stderr, flush=True)
    except Exception as e:
        print(f"HttpPostCall Exception: {e}", file=sys.stderr, flush=True)
