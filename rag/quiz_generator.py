import os

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from rag.prompts import SINGLE_QUESTION_PROMPT , MULTI_QUESTION_PROMPT
from rag.prompts import QUIZ_PROMPT

# -----------------------------------
# LOAD ENV
# -----------------------------------

# load_dotenv()

# -----------------------------------
# LOAD LLM
# -----------------------------------

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     temperature=0.4
# )

# -----------------------------------
# QUIZ GENERATION FUNCTION
# -----------------------------------

# def generate_quiz(retrieved_docs, num_questions, question_type):

#     # Combine retrieved chunks
#     context = "\n\n".join(
#         [doc.page_content for doc in retrieved_docs]
#     )

#     # Create prompt template
#     prompt = PromptTemplate(
#         template=QUIZ_PROMPT,
#         input_variables=["context", "num_questions"]
#     )

#     # Format final prompt
#     final_prompt = prompt.format(
#         context=context,
#         num_questions=num_questions,
#         question_type=question_type
#     )

#     # Generate response
#     response = llm.invoke(final_prompt)

#     return response.content


def generate_quiz(
    retrieved_docs,
    num_questions,
    question_type,
    api_key
):
    # -----------------------------------
    # CREATE LLM
    # -----------------------------------

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.4,
        google_api_key=api_key
    )

    # ONLY USE BEST MATCHING CHUNK
    context = retrieved_docs[0].page_content

    prompt = MULTI_QUESTION_PROMPT.format(
        context=context,
        num_questions=num_questions,
        question_type=question_type
    )

    response = llm.invoke(prompt)

    return response.content