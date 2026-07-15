from langchain_core.tools import Tool
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
VECTOR_DIR = os.path.join(BASE_DIR, "data", "vector_store")

embedding = OllamaEmbeddings(model="nomic-embed-text")

vectordb = Chroma(
    persist_directory=VECTOR_DIR,
    embedding_function=embedding
)

def search_docs(query: str) -> str:
    """从公司知识库检索相关信息"""
    print("--------------------CHROMA------------------")
    docs = vectordb.similarity_search(query, k=2)
    if not docs:
        return "未找到相关信息"
    return "\n\n".join([d.page_content for d in docs])

chroma_tool = Tool(
    name="Company_Doc_Search",
    func=search_docs,
    description="查询公司内部文档，如请假制度、报销政策、API接入说明等。输入：用户问题。"
)