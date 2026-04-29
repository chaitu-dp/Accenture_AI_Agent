from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
import requests
import os

load_dotenv()

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

API_KEY = os.getenv("API_KEY")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="index.html"
)

@app.post("/improve")
async def improve_prompt(data: dict):

    user_text = data.get("text")
    tone = data.get("tone")

    prompt = f"""
    Rewrite the following text in a {tone} tone.

    Text:
    {user_text}

    Give only one improved response.
    """

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {os.getenv('API_KEY')}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    print(response.text)

    result = response.json()

    try:
        output = result["choices"][0]["message"]["content"]
    except:
        output = "Something went wrong."

    return JSONResponse(content={"result": output})