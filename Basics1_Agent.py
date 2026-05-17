import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_core.models import UserMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
from openai.types.beta import assistant

os.environ["GEMINI_API_KEY"] = "AIzaSyDr2ozE7uDG1EZ5e2I4F8yESXJAsg4-p4k"

async def main():
    print("I am inside funtion")

    model_client = OpenAIChatCompletionClient(model="gemini-1.5-flash-8b")
    assistant = AssistantAgent(name="assitant",model_client=model_client)
    await Console(assistant.run_stream(task="What is 25*8?"))
    await model_client.close()


asyncio.run(main())