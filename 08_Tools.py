#from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

#load_dotenv()

@tool
def calculate_sum(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b


model = ChatOllama(model="qwen3:0.6b", temperature=0)
model_with_tools = model.bind_tools([calculate_sum])
response = model_with_tools.invoke("What is 12 plus 30?")

print("Content:", response.content)
print("Tool calls:", response.tool_calls)