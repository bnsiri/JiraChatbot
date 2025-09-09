
from dotenv import load_dotenv
load_dotenv()   # <--- add this before importing os.getenv

import os
from langchain.chat_models import ChatOpenAI


from langchain.agents import initialize_agent, Tool
#--from langchain.chat_models import ChatOpenAI
from jira_tools import (
    get_issue_details, create_issue, close_issue, list_backlog, move_issue_to_sprint
)
print("OpenAI key loaded:", os.getenv("OPENAI_API_KEY")[:5], "...")

llm = ChatOpenAI(model_name="gpt-4o", temperature=0, openai_api_key=os.getenv("OPENAI_API_KEY"))
llm = ChatOpenAI(
    model_name="gpt-4o",
    temperature=0,
    openai_api_key=os.getenv("OPENAI_API_KEY")
)


tools = [
    Tool(name="Get Issue Details", func=get_issue_details, description="Get details of a Jira issue by key."),
    Tool(name="Create Issue", func=lambda x: create_issue(**x), description="Create a new Jira issue."),
    Tool(name="Close Issue", func=close_issue, description="Close a Jira issue by key."),
    Tool(name="List Backlog", func=list_backlog, description="List backlog issues in a project."),
    Tool(name="Move Issue To Sprint", func=lambda x: move_issue_to_sprint(**x), description="Move an issue to a sprint.")
]

agent = initialize_agent(tools, llm, agent="chat-conversational-react-description", verbose=True)

def process_user_message(message, chat_history):
    return agent.run(input=message, chat_history=chat_history)
