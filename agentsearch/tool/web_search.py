from turtle import title
from unittest import result
from langchain_core import tools
from langchain_core.tools import tool
from tavily import TavilyClient
from typing import List, Dict,Optional

from agentsearch import config

client = TavilyClient(config.TAVILY_API_KEY)

@tool
def advanced_web_search(query: str, max_results: int = 5) ->str:
    """ 高级网络搜索，返回结构化结果。支持学术、新闻、技术查询。 """
    try:
        results = client.search(
            query = query,
            max_results = max_results,
            search_depth = "advanced",
            include_answer = True,
            include_raw_content = True
        )
        formatted = []
        for i, result in enumerate(results['results'],1):
            formatted.append(f"{i}. **{result['title']}**")
            formatted.append(f" 链接: {result['url']}")
            formatted.append(f" 摘要: {result['content'][:200]}...")
            formatted.append("")
        return "\n".join(formatted)
    except Exception as e:
        return f"搜索失败: {str(e)}"