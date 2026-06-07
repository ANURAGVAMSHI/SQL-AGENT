from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

print("Before invoke")

response = llm.invoke("Say hello in one sentence.")

print("After invoke")

print(response.content)