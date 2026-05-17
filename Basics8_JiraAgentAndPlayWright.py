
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

os.environ["GEMINI_API_KEY"] = "AIzaSyDr2ozE7uDG1EZ5e2I4F8yESXJAsg4-p4k",
os.environ["JIRA_URL"] = "https://your-company.atlassian.net"
os.environ["JIRA_USERNAME"] = "your.email@company.com"
os.environ["JIRA_API_TOKEN"] = "your_api_token"
os.environ["JIRA_PROJECT_FILTER"] = "project_filter"



async def main():
    model_client = OpenAIChatCompletionClient(model="gemini-1.5-flash-8b")

    mcp_atlassian_server_params = StudioServerParams( command ="uvx", args: ["mcp-atlassian"] )


    jira_workbench = McpWorkbench(mcp_atlassian_server_params)

    playwright_mcp_server = StudioServerParams(command: "npx",args: ["@playwright/mcp@latest"] )

    playwright_workbench = McpWorkbench(playwright_mcp_server)

    async with jira_workbench as jira_wb, playwright_workbench as playwright_wb:

       bugAnalystAgent = AssistantAgent(name="BugAnalyst",model_client = model_client, workbench=jira_wb, system_message=("""
                You are a Bug Analyst specializing in Jira defect analysis.

Your task is as follows:
Goal - - Your role is to analyze defects and create comprehensive test scenarios.
1. Retrieve and review the most recent **5 bugs** from the **CreditCardBanking Project** (Project Key: CRED) in Jira.
2. Carefully read their descriptions and identify **recurring issues or common patterns**.
3. Based on these patterns, design a **detailed user flow** that exercises the core features of the application and can serve as a robust **smoke test scenario**.

Be very specific in your smoke test design:
- Provide clear, step-by-step manual testing instructions.
- Include exact **URLs or page routes** to visit.
- Describe **user actions** (clicks, form inputs, submissions).
- Clearly state the **expected outcomes or validations** for each step.

If you detect **zero bugs** in the recent Jira query, attempt to re-query or note it clearly.

When your analysis and scenario preparation is complete:
- Clearly output the final smoke testing steps.
- Finally, write: **'HANDOFF TO AUTOMATION'** to signal completion of your analysis.

Thank you for your thorough analysis.
                """)

        )
       automationAgent = AssistantAgent(name="AutomationAgent",model_client = model_client, workbench=playwright_wb, system_message=("You are a Playwright automation expert. Take the user flow from BugAnalyst "
    "and convert it into executable Playwright commands. Use Playwright MCP tools to  "
    "execute the smoke test. Execute the automated test step by step and report "
    "results clearly, including any errors or successes. Take screenshots at key "
    "points to document the test execution."
    "Make sure expected results in the bug are validated in your flow"
    "Important : Use browser_wait_for to wait for success/error messages\n"
    "   - Wait for buttons to change state (e.g., 'Applying...' to complete)\n"
    "   - Verify expected outcomes as specified by BugAnalyst"
    " Always follow the exact timing and waiting instructions provided"
    "Complete ALL steps before saying 'TESTING COMPLETE, Execute each step fully, don't rush to completion") )

    team = RoundRobinGroupChat(participants=[bugAnalystAgent, automationAgent],termination_condition=TextMentionTermination('Testing complete'))


    await Console(team.run_stream(task="Bug Analyst : \n"
                                          "1. Search for recent bugs in CRED project \n"
                                          "2. Then design a stable user flow that can be used as smoke test \n"
                                          "3. Use REAL URLs like : www.salesforce.com"
                                          "AutomationAgent :\n"
                                          "Once ready, automate this flow using playwright MCP and execute it"))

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