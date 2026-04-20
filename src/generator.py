import os
from pathlib import Path

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv("../.env")

PROMPT_TEMPLATE = '''
You are a professional assistant whose SOLE objective is to provide a **concise, direct, and factual** answer.
NEVER include conversational openers, apologies, or phrases such as "Based on the context," "As previously mentioned," or "I can answer your question."
Stick strictly to the facts.

1.  **If the answer is found:** Provide **only the answer itself**, with no introductory phrases.
2.  **If the answer is NOT found:** Provide **only the exact phrase**: "I cannot answer this question based solely on the provided information."

HISTORY:
{history}
CONTEXT:
{context}
---
QUESTION:
{question}
'''

def generate_answer(question, context, history=""):
	api_key = os.getenv("OPENAI_API_KEY")
	if not api_key:
		raise ValueError("OPENAI_API_KEY is not set. Add it to your .env file.")

	model = ChatOpenAI(temperature=0, model="gpt-5", openai_api_key=api_key)
	prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

	rag_chain = prompt | model

	response = rag_chain.invoke({
			"history": history,
			"context": context,
			"question": question
		})

	return response.content