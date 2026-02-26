"""
通用配置文件
"""
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# API Key
API_KEY = os.getenv("GOOGLE_API_KEY", "")

if not API_KEY:
    raise ValueError("请设置 GOOGLE_API_KEY 环境变量或在 .env 文件中配置")
