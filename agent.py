from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import SYSTEM_PROMPT
from sql_executor import execute_sql

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),

    temperature=0
)

def ask_agent(question):

    print("STEP 1")

    prompt = f"""
{SYSTEM_PROMPT}

Question:
{question}

Return ONLY SQL.
"""

    print("STEP 2")

    response = llm.invoke(prompt)

    print("STEP 3")

    sql = response.content.strip()

    print(sql)

    print("STEP 4")

    result = execute_sql(sql)

    print("STEP 5")

    return sql, result