import asyncio

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination, MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat, SelectorGroupChat
from autogen_agentchat.ui import Console
from autogen_core.models import UserMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.tools.mcp import McpWorkbench
from openai.types.beta import assistant
from pip._internal.utils import filesystem

os.environ["GEMINI_API_KEY"] = "AIzaSyDr2ozE7uDG1EZ5e2I4F8yESXJAsg4-p4k"

async def main():
   filesystem_server_params = StudioServerParams( command ="npmx",
                                                  args=[
                                                      "-y",
                                                      "@modelcontextprotocol/server-filesystem"
                                                      "/Users/sjpat/Desktop/AgenticAi"
                                                  ], read_timeout_seconds=60
                                                  )

   fs_workbench = McpWorkbench(filesystem_server_params)

   async with fs_workbench as fs_wb:

       model_client = OpenAIChatCompletionClient(model="gemini-1.5-flash-8b")
       assistant = AssistantAgent(name="MathTutor",model_client = model_client, workbench=fs_workbench, system_message="You are helpful math tutor. Help the user solve math problems step by step" "When the user says 'THANKS DONE' or similar , acknowledge and say 'LESSON COMPLETE'. You have access to File System")

   user_proxy = UserProxyAgent(name = "Student")

   #Create a team with text termination

   team = RoundRobinGroupChat(participants=[user_proxy, math_tutor],
                              termination_condition=TextMentionTermination("LESSON COMPLETE"))

   await Console(team.run_stream(task="I need help with algebra problem. Tutor, feel free to create files to help with student learning"))

asyncio.run(main())


#How to save the state and transfer from 1 agent to another agent
#{
# "mcpServers": {
#    "filesystem": {
#      "command": "npx",
#      "args": [
#       "-y",
#        "@modelcontextprotocol/server-filesystem",
#        "/Users/username/Desktop",
#        "/path/to/project"
#     ]
#   }
#  }
#}