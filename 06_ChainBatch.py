
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt = ChatPromptTemplate.from_template(
    "Write benifits of {topic}."
)
model = ChatOllama(model="qwen3:0.6b", temperature=0)
parser = StrOutputParser()

# Connect the three steps: prompt, then model, then parser
chain = prompt | model | parser

# Run the whole chain with one call
result = chain.batch([{"topic": "the banana"}, {"topic": "doctor"}])

print(result)