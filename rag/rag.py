import os

from dotenv import load_dotenv

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_community.document_loaders import UnstructuredWordDocumentLoader
from langchain_huggingface import HuggingFaceEmbeddings

#Carrega variáveis de ambiente do arquivo .env
load_dotenv()

os.environ['HUGGINGFACE_API_KEY'] = os.getenv('HUGGINGFACE_API_KEY')

if __name__ == "__main__":
    file_path = 'rag/data/lista_mercearia.docx'

    # Carrega o arquivo de texto
    loader = UnstructuredWordDocumentLoader(file_path)
    docs = loader.load()

    # Divide o texto em pedaços menores
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = text_splitter.split_documents(docs)

    persist_directory = "app/chroma_data"

    # Cria embeddings usando HuggingFaceEmbeddings
    embedding = HuggingFaceEmbeddings()

    vector_store = Chroma(
        embedding_function=embedding,
        persist_directory=persist_directory,
    )
    vector_store.add_documents(chunks)

    # Cria um banco de dados Chroma para armazenar os embeddings
    # db = Chroma.from_documents(chunks, embeddings, persist_directory="chroma_data")

    # # Persiste os dados no disco
    # db.persist()