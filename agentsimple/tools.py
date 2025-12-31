from langchain_core.tools import tool
from datetime import datetime

@tool
def get_current_time(city: str = "北京") -> str:
    """获取指定城市的当前时间"""
    return f"当前时间是{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}，城市是{city}"

@tool
def get_current_weather(city: str = "北京") -> str:
    """获取指定城市的当前天气"""
    return f"当前天气是{city}的天气晴朗，气温20度"
    