import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

while True:
    question = input("\nAsk your question (type 'exit' to quit): ").lower()

    if question == "exit":
        break

    # Total students
    elif question == "count students":
        cursor.execute("SELECT COUNT(*) FROM students")

    # First 5 students
    elif question == "show first 5 students":
        cursor.execute("SELECT * FROM students LIMIT 5")

    # First 10 students
    elif question == "show first 10 students":
        cursor.execute("SELECT * FROM students LIMIT 10")

    # Average GPA
    elif question == "average post semester gpa":
        cursor.execute("SELECT AVG(Post_Semester_GPA) FROM students")

    elif question == "average pre semester gpa":
        cursor.execute("SELECT AVG(Pre_Semester_GPA) FROM students")

    # Highest GPA
    elif question == "highest post semester gpa":
        cursor.execute("SELECT MAX(Post_Semester_GPA) FROM students")

    # Lowest GPA
    elif question == "lowest post semester gpa":
        cursor.execute("SELECT MIN(Post_Semester_GPA) FROM students")

    # STEM students
    elif question == "count stem students":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Major_Category='STEM'
        """)

    # Business students
    elif question == "count business students":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Major_Category='Business'
        """)

    # Medical students
    elif question == "count medical students":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Major_Category='Medical'
        """)

    # Humanities students
    elif question == "count humanities students":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Major_Category='Humanities'
        """)

    # Freshman
    elif question == "count freshman":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Year_of_Study='Freshman'
        """)

    # Sophomore
    elif question == "count sophomore":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Year_of_Study='Sophomore'
        """)

    # Junior
    elif question == "count junior":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Year_of_Study='Junior'
        """)

    # Senior
    elif question == "count senior":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Year_of_Study='Senior'
        """)

    # High burnout
    elif question == "count high burnout":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Burnout_Risk_Level='High'
        """)

    # Medium burnout
    elif question == "count medium burnout":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Burnout_Risk_Level='Medium'
        """)

    # Low burnout
    elif question == "count low burnout":
        cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE Burnout_Risk_Level='Low'
        """)

    # Average AI hours
    elif question == "average genai hours":
        cursor.execute("""
        SELECT AVG(Weekly_GenAI_Hours)
        FROM students
        """)

    # Highest AI hours
    elif question == "highest genai hours":
        cursor.execute("""
        SELECT MAX(Weekly_GenAI_Hours)
        FROM students
        """)

    # Average Skill Retention
    elif question == "average skill retention":
        cursor.execute("""
        SELECT AVG(Skill_Retention_Score)
        FROM students
        """)

    # Top 10 GPA
    elif question == "top 10 gpa":
        cursor.execute("""
        SELECT Student_ID, Post_Semester_GPA
        FROM students
        ORDER BY Post_Semester_GPA DESC
        LIMIT 10
        """)

    else:
        print("\n❌ Question not supported.")
        continue

    result = cursor.fetchall()

    print("\n✅ Answer:\n")
    print(result)

conn.close()