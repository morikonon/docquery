import os

from loader import load_documents
from chunker import chunk_text
from embedder import build_vectorstore
from retriever import get_retrieve
from generator import generate_answer

if __name__ == "__main__":
	docs = load_documents("/Users/muhameddaniar/Desktop/MLProjects/RAG/data/my_life.txt")
	print(f"Docs downloaded: {len(docs)}")
	print()

	chunks = chunk_text(docs[0].page_content)
	print(f"We chunked text: {len(chunks)}")
	print()

	vectorstore = build_vectorstore(chunks)
	print(f"We created vectorstore succesfully")
	print()

	question = "Who am I?"

	retrieve = get_retrieve(question, vectorstore=vectorstore)
	print(retrieve)
	print()

	print()
	final_answer = generate_answer(question=question, context=retrieve)
	print(f"Question: {question}")
	print(f"Answer: {final_answer}")






