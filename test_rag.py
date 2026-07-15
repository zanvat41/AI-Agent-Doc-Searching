from dotenv import load_dotenv
load_dotenv()

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
import os

# ========== 路径 ==========
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VECTOR_DIR = os.path.join(BASE_DIR, "data", "vector_store")

# ========== Embedding（必须和建库时一致）==========
embedding = OllamaEmbeddings(model="nomic-embed-text")

vectordb = Chroma(
    persist_directory=VECTOR_DIR,
    embedding_function=embedding
)

# ========== 检索测试 ==========
query = "请假需要什么流程？"
results = vectordb.similarity_search(query, k=2)

print("🔍 检索结果：")
for i, doc in enumerate(results, 1):
    print(f"\n--- 结果 {i} ---")
    print(doc.page_content)