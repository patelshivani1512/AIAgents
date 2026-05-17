import asyncio

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_core.models import UserMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
from openai.types.beta import assistant

os.environ["GEMINI_API_KEY"] = "AIzaSyDr2ozE7uDG1EZ5e2I4F8yESXJAsg4-p4k"

async def main():
    print("I am inside funtion")

    model_client = OpenAIChatCompletionClient(model="gemini-1.5-flash-8b")
    agent1 = AssistantAgent(name="Helper",model_client=model_client)

    agent2 = AssistantAgent(name="BackUpHelper", model_client=model_client)

    await Console(agent1.run_stream(task= "My favourite color is blue"))
    state = await agent1.save_state()

    with open("memory.json","w") as f:
        json.dump(state,f , default=str)

    with open("memory.json","r") as f:
        saved_state = json.load(f)

    await agent2.load_state(saved_state)

    await Console(agent2.run_stream(task= "My favourite color is blue"))

    await model_client.close()

asyncio.run(main())


#How to save the state and transfer from 1 agent to another agent

