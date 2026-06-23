import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field
from strands import Agent
from strands.models.gemini import GeminiModel

load_dotenv()

# 1. Define your schema
class MovieReview(BaseModel):
    """Analyze a movie review."""
    title: str = Field(description="Movie title")
    rating: int = Field(description="Rating from 1-10", ge=1, le=10)
    genre: str = Field(description="Primary genre")
    sentiment: str = Field(description="Overall sentiment: positive, negative, or neutral")
    summary: str = Field(description="Brief summary of the review")

# 2. Instantiate the model
model = GeminiModel(
    client_args={
        "api_key": os.environ.get("GOOGLE_GEMINI_API"),
    },
    model_id="gemini-2.5-flash"
)

# 3. Instantiate the agent
agent = Agent(model=model)

# 4. Invoke the agent
result = agent(
    """
    Just watched "The Matrix" - what an incredible sci-fi masterpiece!
    The groundbreaking visual effects and philosophical themes make this
    a must-watch. Keanu Reeves delivers a solid performance. 9/10!
    """,
    structured_output_model=MovieReview
)

# --- FIX HERE: Extract using the 'structured_output' attribute ---
review_data = result.structured_output

# 5. Print results safely using the extracted Pydantic model
print(f"Movie: {review_data.title}")
print(f"Rating: {review_data.rating}/10")
print(f"Genre: {review_data.genre}")
print(f"Sentiment: {review_data.sentiment}")