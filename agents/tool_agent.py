from langchain_openai import ChatOpenAI
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool

from app.config import OPENAI_API_KEY
from tools import calculate, save_note, list_notes, generate_report


@tool
def tool_calculate(expression: str) -> str:
    """Evaluate a math expression like '2 + 3 * 4'."""
    return calculate(expression)

@tool
def tool_save_note(content: str) -> str:
    """Save a note to the database."""
    return save_note(content)

@tool
def tool_list_notes(_: str = "") -> str:
    """List all saved notes."""
    return list_notes()

@tool
def tool_generate_report(topic: str) -> str:
    """Generate a short business report for a topic."""
    return generate_report(topic)


TOOLS = [tool_calculate, tool_save_note, tool_list_notes, tool_generate_report]

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI agent. Use tools when needed. Be concise."),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])


def build_agent():
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        api_key=OPENAI_API_KEY,
        temperature=0,
    )
    agent = create_openai_tools_agent(llm, TOOLS, PROMPT)
    return AgentExecutor(agent=agent, tools=TOOLS, verbose=True)


agent_executor = build_agent()


def run_agent(prompt: str) -> dict:
    result = agent_executor.invoke({"input": prompt})
    return {
        "result": result.get("output", ""),
        "tools_used": [],  # بعداً می‌توانیم پر کنیم
        "status": "success",
    }