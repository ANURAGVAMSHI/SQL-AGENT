import streamlit as st
import pandas as pd

from agent import ask_agent

st.set_page_config(
    page_title="AI SQL Agent",
    page_icon="🤖",
    layout="wide"
)

# ------------------ Sidebar ------------------

with st.sidebar:
    st.title("🤖 AI SQL Agent")

    st.markdown("### Dataset")
    st.write("AI Student Impact Dataset")

    st.markdown("---")

    st.write("### Database")
    st.write("SQLite")

    st.markdown("---")

    st.write("### Model")
    st.write("Gemini 2.5 Flash")

    st.markdown("---")

    st.subheader("💡 Example Questions")

    examples = [
        "How many students are there?",
        "Show first 10 students",
        "How many Business students are there?",
        "How many STEM students are there?",
        "Which major has the highest average Post_Semester_GPA?",
        "Compare average Post_Semester_GPA by Major_Category",
        "Which Year_of_Study has the highest average GPA?",
        "What is the average Weekly_GenAI_Hours?",
        "How many students have High burnout risk?",
        "Show top 10 students by Post_Semester_GPA",
        "Which major uses GenAI the most?",
        "Compare burnout risk across majors",
        "Give me insights from this dataset"
    ]

    for q in examples:
        st.write("•", q)

# ------------------ Main UI ------------------

st.title("🤖 AI SQL Database Agent")

st.markdown("---")

question = st.text_input(
    "Ask anything about your dataset"
)

if st.button("Ask"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner("Thinking..."):
            sql, result = ask_agent(question)

        st.markdown("---")

        st.subheader("📝 Generated SQL")
        st.code(sql, language="sql")

        st.subheader("📊 Results")

        if result["success"]:

            if len(result["data"]) == 0:
                st.info("No records found.")

            else:
                df = pd.DataFrame(result["data"])
                st.dataframe(df, use_container_width=True)

                st.success(
                    f"Returned {len(result['data'])} rows."
                )

        else:
            st.error(result["error"])