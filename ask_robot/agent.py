#! /usr/bin/env python3
"""
LlamaIndex query engine that's used for asking questions about documents.

Read more:
https://docs.llamaindex.ai/en/stable/
"""

import chromadb
import torch
from llama_index.core import (
    Settings,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
)
from llama_index.core.query_engine import BaseQueryEngine
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.vector_stores.chroma import ChromaVectorStore

from common.contants import env

# Settings control global defaults
Settings.chunk_size = 1024
Settings.chunk_overlap = 200
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-large-en-v1.5")
Settings.llm = Ollama(
    model=env["MODEL"],
    request_timeout=30.0,
    device="cuda" if torch.cuda.is_available() else "cpu",
)
Settings.llm.system_prompt = env["SYSTEM_PROMPT"]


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
