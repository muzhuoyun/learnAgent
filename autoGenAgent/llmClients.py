from autogen_ext.models.openai import OpenAIChatCompletionClient

# 从.env文件加载环境变量 使用 dotenv库
from dotenv import load_dotenv
load_dotenv()

import os

def create_openai_model_client():
    """创建并配置 OpenAI 模型客户端"""
    model = "gpt-4.1-free"
    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
    
    print(f"  Model: {model}")
    print(f"  API Key: {api_key[:5]}...")  # 显示API密钥的前5个字符
    print(f"  Base URL: {base_url}")
    
    # 检查是否是标准的OpenAI模型
    openai_models = ["gpt-4", "gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo", "gpt-3.5-turbo-16k"]
    is_openai_model = model in openai_models and base_url == "https://api.openai.com/v1"
    
    if is_openai_model:
        return OpenAIChatCompletionClient(
            model=model,
            api_key=api_key,
            base_url=base_url
        )
    else:
        # 对于非OpenAI模型，需要提供model_info
        return OpenAIChatCompletionClient(
            model=model,
            api_key=api_key,
            base_url=base_url,
            model_info={
                "max_tokens": 32768,  # GLM模型通常支持较大的上下文
                "vision": False,      # 假设不支持视觉
                "function_calling": True,  # GLM模型通常支持函数调用
                "json_output": True,  # 支持JSON输出
                "family": "glm"       # 模型家族
            }
        )


