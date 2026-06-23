from google import genai
from strands import Agent
from strands.models.gemini import GeminiModel
from dotenv import load_dotenv
import os
load_dotenv()
model = GeminiModel(
    client_args={
        "api_key": os.environ.get("GOOGLE_GEMINI_API"),
    },
    model_id="gemini-2.5-flash",
    gemini_tools=[
        genai.types.Tool(google_search=genai.types.GoogleSearch()),
    ],
)

agent = Agent(model=model)
response = agent("What are the latest AI news today?")
print(response)