from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Initialize embedding model (new correct import)
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Text splitter (new correct import)
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500, 
    chunk_overlap=50
)

def store_embeddings(docs):
    """Split documents and save FAISS index locally"""
    chunks = text_splitter.split_documents(docs)
    vectorstore = FAISS.from_documents(chunks, embedding_model)
    vectorstore.save_local("faiss_index")   # Fixed: use vectorstore.save_local
    return vectorstore

def retrieve_chunks(query: str, top_k: int = 3):
    """Retrieve similar chunks from FAISS index"""
    vectorstore = FAISS.load_local(
        "faiss_index", 
        embedding_model, 
        allow_dangerous_deserialization=True   # Required for newer versions
    )
    results = vectorstore.similarity_search(query, k=top_k)
    return [doc.page_content for doc in results]