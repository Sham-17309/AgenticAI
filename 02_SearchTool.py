from agents import Agent, Runner, WebSearchTool


import os
import asyncio



#os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

MODEL = "qwen3:0.6b"

weather_agent = Agent(
    name="Weather Agent",
    instructions="Answer weather questions using the WebSearchTool tool.",
    tools=[WebSearchTool()],
    model=MODEL,
)

async def main():
    result = await Runner.run(weather_agent, "what is the weather in Delhi?")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())