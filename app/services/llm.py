from google import genai
import os
from google.genai import types
from dotenv import load_dotenv
from .prompts import DATA_ANALYST_PROMPT, CUSTOMER_SUPPORT_PROMPT, build_prompt


load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY", default="")

CLIENT = genai.Client(api_key=api_key)
MODEL_ID = "gemini-2.5-flash"

# prompt = """You are a data analyst and your role is to analyze the data and provide answers based on the analysis.
# """

def generate_response(context: str, question: str, role_prompt: str = CUSTOMER_SUPPORT_PROMPT):
    full_prompt = build_prompt(role_prompt, context, question)
    response = CLIENT.models.generate_content(
        model=MODEL_ID,
        contents=full_prompt,
        config={
            "temperature": 0.2,
            "max_output_tokens": 1024
        }
    )
    return response.text






