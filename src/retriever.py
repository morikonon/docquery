def get_retrieve(question, vectorstore):

	docs = vectorstore.similarity_search(question, k=3)

	answer = "\n".join([doc.page_content for doc in docs])
	
	return answer
	
