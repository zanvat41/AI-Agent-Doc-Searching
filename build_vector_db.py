from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
import os

# ========== 路径 ==========
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_DIR = os.path.join(BASE_DIR, "data", "docs")
VECTOR_DIR = os.path.join(BASE_DIR, "data", "vector_store")

print("📂 Loading docs from:", DOCS_DIR)

# ========== 文档加载（最稳，不用 unstructured）==========
loader = DirectoryLoader(
    DOCS_DIR,
    glob="**/*.md",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"},
    show_progress=True,
    silent_errors=True
)

docs = loader.load()
print(f"✅ Loaded {len(docs)} documents")

# ========== 文本切分 ==========
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
splits = splitter.split_documents(docs)
print(f"✅ Split into {len(splits)} chunks")

# ========== Embedding：Ollama（本地，无 API Key）==========
embedding = OllamaEmbeddings(
    model="nomic-embed-text"   # Ollama 本地嵌入模型
)

# ========== 构建 Chroma 向量库 ==========
vectordb = Chroma.from_documents(
    documents=splits,
    embedding=embedding,
    persist_directory=VECTOR_DIR
)

print("✅ Chroma vector store built at:", VECTOR_DIR)