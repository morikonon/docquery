from sentence_transformers import SentenceTransformer
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_community.vectorstores import Chroma

def build_vectorstore(chunks, model_name = "sentence-transformers/all-MiniLM-L6-v2"):
	embedder = HuggingFaceBgeEmbeddings(model_name=model_name)
	vectorstore = Chroma.from_documents(documents=chunks, embedding=embedder)
	return vectorstore



