from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

def chunk_text(text, chunk_size=800, chunk_overlap=100):
	text_splitter = RecursiveCharacterTextSplitter(
		chunk_size=chunk_size,
		chunk_overlap=chunk_overlap
	)
	text = [Document(page_content=text)]
	chunks = text_splitter.split_documents(text)

	return chunks
