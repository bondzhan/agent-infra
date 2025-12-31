from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables from a .env file if present
load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

result = llm.invoke("请用中文解释什么是Langchain?")

print(result.content)
    
