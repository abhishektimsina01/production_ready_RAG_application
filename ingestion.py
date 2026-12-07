import pymupdf4llm
from langchain_text_splitters import RecursiveCharacterTextSplitter, MarkdownHeaderTextSplitter
from langchain_chroma import Chroma
from elasticsearch import Elasticsearch
from dotenv import load_dotenv
import os

load_dotenv()

mark_down_separator = [
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3"),
    ("####", "Header 4")
]

splitter = MarkdownHeaderTextSplitter(headers_to_split_on = mark_down_separator)

def parseDocument(file_path):
    markdown = pymupdf4llm.to_markdown(file_path)
    markdown_chunks = splitter.split_text(file_path)
    return markdown_chunks

print(parseDocument("Attention.pdf"))

def ingestInVectorStore():
    pass

def ingestInElasticSearch():
    pass