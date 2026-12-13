
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage


model = ChatOllama(model="qwen3:0.6b", temperature=0)
messages = [
    SystemMessage(content="You are a helpful Python teacher. Keep answers short."),
    HumanMessage(content="Explain LLM."),
]

response = model.invoke(messages)
print(response.content)