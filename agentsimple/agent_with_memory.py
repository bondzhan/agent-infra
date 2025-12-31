from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from dataclasses import dataclass
from dotenv import load_dotenv

# Support running both as `uv run agent/agent_with_memory.py` and `uv run -m agent.agent_with_memory`
try:
    from agentsimple.tools import get_current_time, get_current_weather  # when run as module
except Exception:  # pragma: no cover
    from tools import get_current_time, get_current_weather  # when run as a script

load_dotenv()

@dataclass
class Context:
    user_id: str

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
tools = [get_current_time, get_current_weather]
checkpointer = InMemorySaver()

agent = create_agent(
    model = model,
    tools = tools,
    system_prompt = "你是一个有帮助的助手，能查询天气和时间",
    checkpointer = checkpointer,
    context_schema = Context
)

config = {"configurable": {"thread_id": "user1"}}

result1 = agent.invoke(
    {"messages": [{"role": "user", "content": "上海天气如何？"}]},
    config = config,
    context = Context(user_id = "user1")
)

print("第一次:", result1["messages"][-1].content)

result2 = agent.invoke(
    {"messages": [{"role":"user","content":"谢谢！"}]},
    config = config,
    context = Context(user_id="user2")
)

print("第二次：", result2["messages"][-1].content)

