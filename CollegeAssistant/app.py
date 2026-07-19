from langchain.agents import AgentExecutor
from langchain.agents import create_tool_calling_agent

from langchain_core.prompts import ChatPromptTemplate

from langchain_ollama import ChatOllama

from tools import (
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator
)

# LLM
llm = ChatOllama(
    model="qwen3"
)

# Tools
tools = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator
]

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a helpful College Assistant.

Whenever the user asks about:
- Attendance
- Results
- Fees
- Library Fine
- Hostel Fee

Use the appropriate tool.

For queries requiring multiple calculations,
use multiple tools and combine the results.
"""
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)

# Agent
agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

# Executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

# Chat Loop
while True:
    query = input("\nYou: ")

    if query.lower() == "exit":
        break

    response = agent_executor.invoke(
        {
            "input": query
        }
    )

    print("\nAssistant:")
    print(response["output"])
