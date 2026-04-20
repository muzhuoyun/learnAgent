import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.llmApiClient import HelloAgentsLLM
from llmAgent import ReflectionAgent
from dotenv import load_dotenv

load_dotenv()  # 加载 .env 文件中的环境变量

if __name__ == "__main__":

    # 初始化LLM客户端
    llmClient = HelloAgentsLLM(model=os.getenv("LLM_MODEL_ID"), 
                               apiKey=os.getenv("LLM_API_KEY"), 
                               baseUrl=os.getenv("LLM_BASE_URL"))

    # 创建反思智能体实例
    reflection_agent = ReflectionAgent(llm_client=llmClient, max_iterations=3)

    # 定义一个需要解决的编程任务
    task_description = "编写一个函数，输入一个整数n，返回第n个斐波那契数。要求算法效率尽可能高。"

    # 运行反思智能体来解决任务
    reflection_agent.run(task_description)