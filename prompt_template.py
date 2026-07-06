from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)
template=PromptTemplate(template="Write an artivle on the topic of {topic}")
prompt=template.invoke({'topic':'AI'})
response = model.invoke(prompt)

print(response.text)