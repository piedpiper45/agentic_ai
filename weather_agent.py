# from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver
import requests
import os

load_dotenv()

# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.1-flash-lite"
# )

llm = ChatOpenAI(
    model="gpt-4o-mini"
)

print(os.getenv("OPENAI_API_KEY"))
@tool
def getWeatherData(city: str):
    """
    Get the current weather information for a city using openweathermap api
    """
    api_key = "0466cbde7c464dd7f56717dc5a926737"
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    response = requests.get(url, params)

    if response.status_code == 200:
        return response.json()
    return "Unable to find weather data"


agent = create_agent(
    model=llm,
    system_prompt="You are an AI weather assistant who answer queries about current weather. You use tools to collect real time weather information. Use emojis to draft your responses",
    tools=[getWeatherData],
    checkpointer=InMemorySaver()
)

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": user_input}
        ]
    }, config={"configurable": {"thread_id": 1}})
    print(response["messages"][-1].text)