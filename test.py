from agent import get_agent
from langchain_core.messages import HumanMessage
from database import init_db

init_db()


agent = get_agent("gemini-3.5-flash-lite")

config = {
    "configurable": {
        "thread_id": "test_thread_id",
    }
}

for message_chunk, metdata in agent.stream(
    {"messages": [HumanMessage(content="Hello!, What is my name ?")]},
    config=config,
    stream_mode="messages",
):
    if message_chunk.content:
        print(message_chunk.content, end="", flush=True)
