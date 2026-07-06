from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)
template=PromptTemplate(template="Write an artivle on the topic of {topic}",input_variables=["topic"])
template2=PromptTemplate(template="create 4 mcq with answerd based on article\n {article}",input_variables=["articles"])

chain=template | model | StrOutputParser
response = model.invoke(prompt)

print(response.text)