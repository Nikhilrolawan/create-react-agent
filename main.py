from llms.gemini import GeminiLLM
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

llm = GeminiLLM(
    model_name= "gemini-flash-2.5-lite",
    api_key=api_key,
)

llm.invoke("Hi gemini")