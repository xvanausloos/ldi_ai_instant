import html
import os

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from openai import OpenAI, OpenAIError

app = FastAPI()

# Vercel: set OPENAI_API_KEY in Project → Settings → Environment Variables.
# Optional: OPENAI_MODEL (default below).
DEFAULT_MODEL = "gpt-5-nano"


@app.get("/", response_class=HTMLResponse)
def instant() -> HTMLResponse:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        body = (
            "<html><head><title>Configuration</title></head><body>"
            "<h1>Missing API key</h1>"
            "<p>Add <code>OPENAI_API_KEY</code> in Vercel → Project → "
            "Settings → Environment Variables, then redeploy.</p>"
            "</body></html>"
        )
        return HTMLResponse(content=body, status_code=503)

    model = os.environ.get("OPENAI_MODEL", DEFAULT_MODEL)
    client = OpenAI(api_key=api_key)
    message = (
        "You are on a website that has just been deployed to production for "
        "the first time! Please reply with an enthusiastic announcement to "
        "welcome visitors to the site, explaining that it is live on "
        "production for the first time!"
    )
    messages = [{"role": "user", "content": message}]
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
        )
    except OpenAIError as exc:
        err = html.escape(str(exc))
        model_esc = html.escape(model)
        body = (
            f"<html><head><title>OpenAI error</title></head><body>"
            f"<h1>OpenAI request failed</h1><p>{err}</p>"
            "<p>Check the model name "
            f"(<code>{model_esc}</code>), billing, and API access.</p>"
            "</body></html>"
        )
        return HTMLResponse(content=body, status_code=502)

    content = response.choices[0].message.content
    reply = (content or "").replace("\n", "<br/>")
    page = (
        "<html><head><title>Live in an Instant!</title></head>"
        f"<body><p>{reply}</p></body></html>"
    )
    return HTMLResponse(content=page)
