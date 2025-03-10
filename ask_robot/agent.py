#! /usr/bin/env python3
"""
LlamaIndex query engine that's used for asking questions about documents.

Read more:
https://docs.llamaindex.ai/en/stable/
"""

import chromadb
from pathlib import Path
from dotenv import dotenv_values
from llama_index.core import (
    Settings,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
)
from llama_index.core.query_engine import BaseQueryEngine
from llama_index.llms.openai import OpenAI
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.openai import OpenAIEmbedding

# Load environment variables
parent_dir = Path(__file__).parent.parent
env = dotenv_values(parent_dir / ".env")

api_key = env.get("OPENAI_API_KEY")

# Ensure the API key is set
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is not set")

# Set both LLM and embedding model with the API key
Settings.llm = OpenAI(model="gpt-4", api_key=api_key)
Settings.embed_model = OpenAIEmbedding(model="text-embedding-ada-002", api_key=api_key)

def create_query_engine(
    ticker: str, files: list[str], chroma_client: chromadb.Client
) -> BaseQueryEngine:
    """Creates a query engine for a list of files."""

    chroma_collection = chroma_client.create_collection(ticker)
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    documents = SimpleDirectoryReader(input_files=files).load_data()
    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=storage_context,
        embed_model=Settings.embed_model,
    )
    query_engine = index.as_query_engine(
        llm=Settings.llm,
    )

    return query_engine


