from strands import Agent
from strands.models.gemini import GeminiModel
from strands_tools import calculator
from dotenv import load_dotenv
import os
load_dotenv()
model = GeminiModel(
    client_args={
        "api_key": os.environ.get("GOOGLE_GEMINI_API"),
    },
    # **model_config
    model_id="gemini-2.5-flash",
    params={
        # some sample model parameters
        "temperature": 0.7,
        "max_output_tokens": 2048,
        "top_p": 0.9,
        "top_k": 40
    }
)

agent = Agent(model=model, tools=[calculator])
response = agent("What is 2+2")
print(response)