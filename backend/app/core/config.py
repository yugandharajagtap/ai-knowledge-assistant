from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

# 🔥 Load .env manually
load_dotenv()

class Settings(BaseSettings):
    HF_TOKEN: str
    PINECONE_API_KEY: str = os.getenv("PINECONE_API_KEY")
    PINECONE_ENV: str = os.getenv("PINECONE_ENV")
    PINECONE_INDEX: str = os.getenv("PINECONE_INDEX")
    
settings = Settings()