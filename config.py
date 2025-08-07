from dotenv import load_dotenv
from agents import  RunConfig,AsyncOpenAI, OpenAIChatCompletionsModel
import os
load_dotenv()
external_client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),  
    base_url=os.getenv('BASE_URL')
)
external_model = OpenAIChatCompletionsModel(
    model = 'gemini-2.0-flash',
    openai_client=external_client
)
config = RunConfig(
    model = external_model,
    model_provider=external_client,
    tracing_disabled=True
)