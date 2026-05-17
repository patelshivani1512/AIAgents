import asyncio

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination, MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat, SelectorGroupChat
from autogen_agentchat.ui import Console
from autogen_core.models import UserMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
from openai.types.beta import assistant

os.environ["GEMINI_API_KEY"] = "AIzaSyDr2ozE7uDG1EZ5e2I4F8yESXJAsg4-p4k"

async def main():
    print("I am inside funtion")

    model_client = OpenAIChatCompletionClient(model="gemini-1.5-flash-8b")

    researcher = AssistantAgent(name="Researcher",model_client=model_client, system_message="You are researcher.Your role is to do research and provide findings" "Do not write articles or create content - just provide research data and facts")

    writer = AssistantAgent(name="Writer", model_client=model_client , system_message="You are a writer. Your role is to take a research information and create a well-written articles. Wait for research to be provided, then write the content")

    critic = AssistantAgent(name="Critic" ,model_client=model_client, system_message="You are a critic. Review written content and provide feedback. Say 'Terminate' when satisfied with final result")

    text_termination = TextMentionTermination("TERMINATE")
    max_message_termination = MaxMessageTermination(max_messages=15)

    termination= text_termination | max_message_termination
    team = SelectorGroupChat(participants=[researcher,writer,critic],model_client=model_client,termination=termination_condition,allow_repeated_speaker=True)

    await Console(team.run_stream("Research renewable energy trends and write a brief article about the future "))
    await model_client.close()

asyncio.run(main())


#How to save the state and transfer from 1 agent to another agent

