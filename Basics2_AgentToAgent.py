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
    assistant1 = AssistantAgent(name="MathTutor",model_client=model_client,system_message="You are helpful math tutor.Help the user to solve math problem"
                                "when user says 'thanks done' or similar, acknowledge and say 'LESSON COMPLETE' ")

    assistant2 = AssistantAgent(name="Student", model_client=model_client,
                                system_message="You are Student. Try to ask question to solve your math problem" "When you are satisfied Mention 'Thank you'")

    text_termination = TextMentionTermination("LESSON COMPLETE")
    max_message_termination = MaxMessageTermination(max_messages=15)

    termination = text_termination | max_message_termination
    team = RoundRobinGroupChat(participants=[Student,MathTutor], termination_condition= termination)

    await Console(team.run_stream(task= "I need help with Algebra problem can you help me solve 2*4 + 5"))

asyncio.run(main())


#How to save the state and transfer from 1 agent to another agent

