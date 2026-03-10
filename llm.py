import os
from dotenv import load_dotenv
from google import genai
from google.genai.types import GenerateContentConfig

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

config = GenerateContentConfig(
    max_output_tokens=100,
    system_instruction="you are a helpful assistant."
)

history = []
while True:
    contents = input("User: ")
    if contents.lower() == "bye":
        break
    history.append({"role": "user", "parts": [{"text": contents}]})
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite", 
        contents=history if len(history) < 6 else history[-5:],
        config=config,
    )
    history.append({"role": "model", "parts": [{"text": response.text}]})
    print(f"gemini: {response.text}")
