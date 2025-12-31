from langchain_core.tools import tool
from langchain_community.document_loaders import PyPDFLoader
import tempfile
import os

@tool
def read_pdf_document(pdf_path: str) -> str:
    """读取PDF文档并提取关键内容。输入本地PDF文件路径。"""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
            loader = PyPDFLoader(pdf_path)
            docs = loader.load()
            content = "\n".join([doc.page_content[:500] for doc in docs[:3]])
            return f"文档摘要(前3页): \n{content[:2000]}"
    except Exception as e:
        return f"PDF读取失败: {str(e)}"
