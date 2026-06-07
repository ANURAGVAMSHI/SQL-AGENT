import sqlite3
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

print("="*60)
print(" AI SQL DATABASE AGENT")
print("="*60)

while True:

    question = input("\nAsk a question (type exit): ")

    if question.lower() == "exit":
        break

    prompt = f"""
You are an expert SQL developer.

Database Table Name:
students

Convert the following question into ONLY a SQLite SQL query.

Question:
{question}

Return ONLY SQL.
Do not explain anything.
Do not use markdown.
"""

    response = llm.invoke(prompt)

    sql = response.content.strip()

    print("\nGenerated SQL:\n")
    print(sql)

    try:

        cursor.execute(sql)

        rows = cursor.fetchall()

        print("\nResult:\n")

        for row in rows[:20]:
            print(row)

    except Exception as e:

        print("\nSQL Error:")
        print(e)

conn.close()