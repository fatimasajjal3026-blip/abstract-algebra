# ================= LONG QUESTIONS =================
def long_question_prompt(topic, subtopic, num):
    return f"""
Generate EXACTLY {num} LONG questions from {topic} ({subtopic}).

Rules:
- Number them clearly Q1, Q2, Q3...
- Do NOT include answers

FORMAT:
Q1: question
Q2: question
"""


# ================= SHORT QUESTIONS =================
def short_question_prompt(topic, subtopic, num):
    return f"""
You are REQUIRED to generate EXACTLY {num} SHORT questions.

STRICT RULES:
- Output MUST contain exactly {num} questions
- If you generate fewer, you MUST continue until {num} is reached
- Number them clearly Q1, Q2, Q3...

FORMAT:

Q1: question
Q2: question
Q3: question

Topic: {topic} ({subtopic})
"""


# ================= MCQs =================
def mcq_prompt(topic, subtopic, num):
    return f"""
Generate EXACTLY {num} MCQs from {topic} ({subtopic}).

Rules:
- Must generate exactly {num}
- Number Q1, Q2, Q3...

FORMAT:

Q1: question
A) option
B) option
C) option
D) option

Q2: question
A) option
B) option
C) option
D) option
"""