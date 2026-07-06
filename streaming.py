from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    for chunk in model.stream(user_input):
        print(chunk.text, end="", flush=True)