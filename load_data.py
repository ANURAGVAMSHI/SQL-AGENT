import pandas as pd
from sqlalchemy import create_engine

# Read the CSV file
df = pd.read_csv("ai_student_impact_dataset.csv")

# Create SQLite database
engine = create_engine("sqlite:///company.db")

# Store the data as a SQL table
df.to_sql(
    "students",
    engine,
    if_exists="replace",
    index=False
)

print("Dataset loaded successfully!")

print(df.head())