from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import pypdf
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader
from langchain_core.prompts import PromptTemplate

from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv


load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found")




#env variable
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")


# Load PDF and split into chunks

file_path="./data"
loader=DirectoryLoader(
    file_path,
    glob="*.pdf",
    loader_cls=PyPDFLoader
    
)
documents = loader.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
texts = text_splitter.split_documents(documents)
    
    
    
llm=ChatGroq(model="moonshotai/kimi-k2-instruct-0905", temperature=1) 
    
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(documents=texts, embedding=embeddings, persist_directory="chroma_db")


def retriever_docs(query:str,K:int=3):
    retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k":3})
    docs = retriever.invoke(query)
    
    return docs




if __name__ == "__main__":
    answer=retriever_docs("what is rag")
    for i,doc in enumerate(answer):
        print(f"Document {i+1}")
        print(doc.page_content)
        print("*"*20)
    
