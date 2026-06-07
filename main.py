from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import SYSTEM_PROMPT
from sql_executor import execute_sql

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

print("=" * 60)
print(" AI SQL DATABASE AGENT")
print("=" * 60)

while True:

    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("\nGoodbye! 👋")
        break

    prompt = f"""
{SYSTEM_PROMPT}

Convert the following natural language question into SQLite SQL.

Question:
{question}

   Return ONLY SQL.
"""

    try:

        response = llm.invoke(prompt)

        sql = response.content.strip()

        print("\nGenerated SQL:\n")
        print(sql)

        result = execute_sql(sql)

        if result["success"]:

            print("\nResults:\n")

            if len(result["data"]) == 0:
                print("No rows returned.")

            else:

                for row in result["data"][:20]:
                    print(row)

        else:

            print("\nSQL Error:")
            print(result["error"])

    except Exception as e:

        print("\nAI Error:")
        print(e)