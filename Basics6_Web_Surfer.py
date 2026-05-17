import asyncio

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_core.models import UserMessage
from autogen_ext.agents.web_surfer import MultimodalWebSurfer
from autogen_ext.models.openai import OpenAIChatCompletionClient
from openai.types.beta import assistant

os.environ["GEMINI_API_KEY"] = "AIzaSyDr2ozE7uDG1EZ5e2I4F8yESXJAsg4-p4k"

async def main():
   model_client = OpenAIChatCompletionClient(model="gemini-1.5-flash-8b")

   web_surfer_agent = MultimodalWebSurfer(
       name = "Web Surfer",
       model_client= model_client,
       headless=False,
       animate_actions=True
   )
    agent_team = RoundRobinGroupChat(participants=[web_surfer_agent],max_turns=3)
    await Console(agent_team.run_stream(task="Navigate to Google and search for 'AutoGen framework Python' " ))
    await model_client.close()

asyncio.run(main())


#How to save the state and transfer from 1 agent to another agent

