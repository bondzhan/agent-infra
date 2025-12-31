from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langgraph.prebuilt import create_react_agent
from tool import advanced_web_search,read_pdf_document

class ResearchAgent:
    def __init__(self) -> None:
        self.model = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.1
        )

        system_prompt = """你是一位顶尖的研究员,擅长深度网络研究和知识合成。
        工具说明:
        - advanced_web_search: 专业网络搜索，返回标题+链接+摘要
        - read_pdf_document: 读取PDF文档关键内容

        研究原则:
        1. 先明确问题核心,分解3-5个子问题
        2. 使用专业搜索关键词(学术论文、权威来源优先)
        3. 交叉验证多个来源
        4. 结构化输出: 背影->发现->分析->结论
        5. 引用所有来源

        始终提供可操作的洞察和下一步建议。
        """
        self.tools = [advanced_web_search, read_pdf_document]
        self.agent = create_react_agent(self.model, self.tools, state_modifier=system_prompt)