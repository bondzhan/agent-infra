from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Support running both as `uv run agent/simple_agent.py` and `uv run -m agent.simple_agent`
try:
    from agentsimple.tools import get_current_time, get_current_weather  # when run as module
except Exception:  # pragma: no cover
    from tools import get_current_time, get_current_weather  # when run as a script

load_dotenv()
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
tools = [get_current_time, get_current_weather]

agent = create_agent(model=model, 
    tools=tools,
    system_prompt="你是一个有帮助的助手，能查询天气和时间")

# 测试代理
result = agent.invoke({
    "messages": [{"role": "user", "content": "北京今天天气怎么样？"}]
})
print(result)

# result = agent.invoke({"input": "北京现在是什么天气？"})

# print(result)
