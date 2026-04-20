from langchain_community.document_loaders import TextLoader, PyPDFLoader
import os

def load_documents(path):
    """Загружает .txt файл."""
    loader = TextLoader(path, encoding="utf-8")
    documents = loader.load()
    return documents

def load_txt_document(path):
    """Загружает .txt файл."""
    loader = TextLoader(path, encoding="utf-8")
    documents = loader.load()
    return documents

def load_pdf_document(path):
    """Загружает .pdf файл."""
    loader = PyPDFLoader(path)
    documents = loader.load_and_split() 
    return documents

def load_document_by_type(path, filename):
    """Определяет тип файла и выбирает нужный лоадер."""
    _, ext = os.path.splitext(filename)
    
    if ext.lower() == '.pdf':
        return load_pdf_document(path)
    elif ext.lower() == '.txt':
        return load_txt_document(path)
    else:
        raise ValueError(f"Неподдерживаемый тип файла: {ext}")