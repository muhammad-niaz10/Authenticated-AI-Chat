import google.generativeai as genai
from core.config import GEMINI_API_KEY
from fastapi import HTTPException

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

def model_reply(prompt):
    try:
        respone=model.generate_content(prompt,
         request_options={"timeout": 60})

        if not respone.text:
            raise HTTPException(status_code=500,detail="AI returned empty response. Check API key or prompt")

        return respone.text

    except Exception as e:
        raise HTTPException(status_code=500 , detail=f"AI service failed: {str(e)}")