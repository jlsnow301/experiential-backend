#! /usr/bin/env python3
"""
LlamaIndex query engine that's used for asking questions about documents.

Read more:
https://docs.llamaindex.ai/en/stable/
"""

import chromadb
from llama_index.core import (
    Settings,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
)
from llama_index.core.query_engine import BaseQueryEngine
from llama_index.llms.openai import OpenAI
from llama_index.vector_stores.chroma import ChromaVectorStore

Settings.llm = OpenAI(model="gpt-4")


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
