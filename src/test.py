from langchain.agents import create_agent
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen-local:latest",
    temperature=0.2
)

agent = create_agent(
    model=model,
    system_prompt="Your name is L, you are helpful assistant"
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's your name"}]}
)
print(result["messages"][-1].content_blocks)