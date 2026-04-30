import streamlit as st
from syllabus import books
from prompts import (
    long_question_prompt,
    short_question_prompt,
    mcq_prompt
)
from groq_service import ask_groq

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Abstract Algebra AI Agent",
    page_icon="📘",
    layout="wide"
)

st.title("📘 Abstract Algebra AI Question Generator")

# ================= SIDEBAR MODE SELECTION =================
st.sidebar.title("⚙️ Generation Mode")

mode = st.sidebar.radio(
    "Choose Mode:",
    ["Long Questions", "Short Questions", "MCQs"]
)

st.sidebar.markdown("---")

# ================= BOOK SELECTION =================
book = st.selectbox("Select Book", list(books.keys()))
topic = st.selectbox("Select Topic", list(books[book].keys()))
subtopic = st.selectbox("Select Subtopic", books[book][topic])

num = st.number_input("Number of Questions", 1, 20, 5)

st.markdown("---")


# ================= SAFE PARSER =================
def split_questions(text, expected):
    questions = []
    current = ""

    for line in text.split("\n"):
        if line.strip().startswith("Q"):
            if current:
                questions.append(current.strip())
            current = line
        else:
            current += " " + line

    if current:
        questions.append(current.strip())

    return questions[:expected]


# ================= MAIN LOGIC =================

if mode == "Long Questions":

    st.subheader("📝 Long Questions Mode")

    if st.button("Generate Long Questions"):
        raw = ask_groq(long_question_prompt(topic, subtopic, num))
        st.session_state.long_list = split_questions(raw, num)

    if "long_list" in st.session_state:
        for i, q in enumerate(st.session_state.long_list):

            st.write(q)

            if st.button(f"Get Answer Q{i+1}", key=f"long{i}"):
                ans = ask_groq(
                    f"Give detailed answer:\n{q}"
                )
                st.info(ans)


# ================= SHORT =================
elif mode == "Short Questions":

    st.subheader("✏️ Short Questions Mode")

    if st.button("Generate Short Questions"):
        raw = ask_groq(short_question_prompt(topic, subtopic, num))
        st.session_state.short_list = split_questions(raw, num)

    if "short_list" in st.session_state:
        for i, q in enumerate(st.session_state.short_list):

            st.write(q)

            if st.button(f"Get Answer Q{i+1}", key=f"short{i}"):
                ans = ask_groq(
                    f"Give short answer:\n{q}"
                )
                st.success(ans)


# ================= MCQ =================
elif mode == "MCQs":

    st.subheader("🧠 MCQs Mode")

    if st.button("Generate MCQs"):
        raw = ask_groq(mcq_prompt(topic, subtopic, num))
        st.session_state.mcq_list = split_questions(raw, num)

    if "mcq_list" in st.session_state:
        for i, q in enumerate(st.session_state.mcq_list):

            st.write(q)

            if st.button(f"Answer MCQ {i+1}", key=f"mcq{i}"):
                ans = ask_groq(
                    f"Give ONLY correct option (A/B/C/D):\n{q}"
                )
                st.success(ans)
