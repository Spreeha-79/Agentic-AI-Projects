from autogen_ext.models.openai import OpenAIChatCompletionClient
import asyncio
from autogen_agentchat.agents import AssistantAgent

teacher = AssistantAgent(

    name="Teacher_agent",
    model_client=None
)

student = AssistantAgent(
    name="StudentAgent",
    model_client=None
)

teacher_question = "What is Python?"
student_answer = "Python is a high-level programming language."

chat_messages = [
    {"sender": teacher.name, "message": teacher_question},
    {"sender": student.name, "message": student_answer}

]

print("\nMessages Stored:")

for msg in chat_messages:
    print(f"{msg['sender']} : {msg['message']}")


model_client = OpenAIChatCompletionClient(
    model="qwen2.5:3b",
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

customer_agent = AssistantAgent(
    name="CustomerAgent",
    model_client=model_client,
    system_message="You are a customer looking for a smartphone."
)

retail_agent = AssistantAgent(
    name="RetailAdvisor",
    model_client=model_client,
    system_message="""
You are a smartphone retail expert.
Recommend phones under Rs 20,000.
"""
)


async def main():
    print("\n=== RETAIL CHAT ===\n")
    customer_query = """
I need a smartphone under Rs 20,000.
Good camera and battery.
"""

    advisor_response = await retail_agent.run(
        task=customer_query
    )

    recommendation = advisor_response.messages[-1].content

    print("Retail Advisor:\n")
    print(recommendation)

    print("\n" + "=" * 50)
    print("MESSAGE HISTORY")
    print("=" * 50)

    for msg in advisor_response.messages:
        print(f"\n{msg.source}:")
        print(msg.content)


asyncio.run(main())
