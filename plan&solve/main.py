from llmAgent import PlanAndSolveAgent

# 讲上级目录添加到系统路径，以便导入 llmApiClient 模块
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.llmApiClient import HelloAgentsLLM
from dotenv import load_dotenv

load_dotenv()  # 加载 .env 文件中的环境变量

if __name__ == '__main__':
    # 1. 初始化 LLM 客户端
    

    llmClient = HelloAgentsLLM(model=os.getenv("LLM_MODEL_ID"), 
                               apiKey=os.getenv("LLM_API_KEY"), 
                               baseUrl=os.getenv("LLM_BASE_URL"))
    
    # 2. 创建 PlanAndSolveAgent 实例
    agent = PlanAndSolveAgent(llm_client=llmClient)

    # 3. 提出一个复杂的问题，让智能体来处理
    question = "分析一下中国2025年的就业情况，预测2026年的就业趋势。"
    agent.run(question)