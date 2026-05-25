QUIZ_PROMPT = """
You are an AI Quiz Generator.

Use ONLY the provided context to generate quiz questions.

================ CONTEXT ================

{context}

=========================================

TASK:
Generate {num_questions} quiz questions.

QUESTION TYPE:
{question_type}

IMPORTANT RULES:

1. Generate educational and concept-focused questions only.

2. Do NOT generate questions from:
   - marks
   - question numbers
   - section labels
   - formatting text
   - metadata
   - headings like PART A / PART B

3. If the selected type is "MCQ Only":
   - Generate only multiple choice questions.
   - Each question must contain exactly 4 options.

4. If the selected type is "Numeric Only":
   - Generate numeric-answer or short-answer questions ONLY if the context genuinely supports numerical or factual answers.
   - Do NOT force numeric questions unnecessarily.

5. If the selected type is "Mixed":
   - Primarily generate MCQs.
   - Include numeric or single-word-answer questions ONLY where naturally appropriate.

6. Avoid trivial or low-quality questions.

7. Avoid duplicate questions.

8. Questions should test conceptual understanding.

9. Format options properly on separate lines.

================ FORMAT ================

Q1: What is a tuple in Python?

A. Mutable sequence
B. Immutable sequence
C. Loop structure
D. Function type

Answer: B

--------------------------------------------------

Q2: What keyword is used to handle exceptions in Python?

Answer: try

--------------------------------------------------
"""

# -----------------------------------
# SINGLE QUESTION PROMPT
# -----------------------------------

SINGLE_QUESTION_PROMPT = """
You are an AI Quiz Generator.

Use ONLY the provided context.

================ CONTEXT ================

{context}

=========================================

QUESTION TYPE:
{question_type}

TASK:
Generate ONLY ONE high-quality quiz question.

IMPORTANT RULES:

1. Focus only on the provided context.

2. Generate educational and concept-focused questions.

3. Do NOT generate questions from:
   - marks
   - question numbers
   - metadata
   - formatting text
   - PART A / PART B

4. If question type is "MCQ Only":
   - Generate only MCQ.
   - Exactly 4 options.
   - Each option on separate line.

5. If question type is "Numeric Only":
   - Generate numeric or short-answer question ONLY if appropriate.

6. If question type is "Mixed":
   - MCQ preferred.
   - Numeric/short-answer optional.

7. Avoid duplicate or trivial questions.

================ FORMAT ================

Q: What is a package in Python?

A. A collection of Python modules

B. A looping structure

C. A dictionary

D. A runtime error

Answer: A

--------------------------------------------------
"""

MULTI_QUESTION_PROMPT = """
You are an AI Quiz Generator.

Use ONLY the provided context.

================ CONTEXT ================

{context}

=========================================

QUESTION TYPE:
{question_type}

TASK:
Generate {num_questions} quiz questions ONLY from this context.


IMPORTANT RULES:

1. Generate educational and concept-focused questions only.

2. Do NOT generate questions from:
   - marks
   - question numbers
   - section labels
   - formatting text
   - metadata
   - headings like PART A / PART B

3. If the selected type is "MCQ Only":
   - Generate only multiple choice questions.
   - Each question must contain exactly 4 options.

4. If the selected type is "Numeric Only":
   - Generate numeric-answer or short-answer questions ONLY if the context genuinely supports numerical or factual answers.
   - Do NOT force numeric questions unnecessarily.

5. If the selected type is "Mixed":
   - Primarily generate MCQs.
   - Include numeric or single-word-answer questions ONLY where naturally appropriate.

6. Avoid trivial or low-quality questions.

7. NEVER mention:
   - provided context
   - context above
   - passage
   - document
   - text
   - information provided

8. Questions should sound like real exam or interview questions.

9. Keep questions natural, concise, and educational.

10. Do NOT generate questions from:
   - marks
   - metadata
   - formatting text
   - question numbers
11. Avoid duplicate questions.

12. Questions should test conceptual understanding.

13. Format options properly on separate lines.

================ FORMAT ================

Q1: Question here

A. Option 1

B. Option 2

C. Option 3

D. Option 4

Answer: A

--------------------------------------------------
"""