# -*- coding: utf-8 -*-
"""
下载生成的视频
"""

import httpx
import os
import sys

# 添加父目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import API_KEY

# 视频下载 URL
VIDEO_URL = "https://generativelanguage.googleapis.com/v1beta/files/qspvd8u7532h:download?alt=media"

# 输出路径
OUTPUT_PATH = "d:/Project/mv/output/videos/shot_4-11_eye_contact.mp4"

def download_video():
    """下载视频"""
    print("Downloading video...")

    # 创建输出目录
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    # 添加 API key 到 URL
    url = f"{VIDEO_URL}&key={API_KEY}"

    # 下载视频（允许重定向）
    with httpx.Client(timeout=120, follow_redirects=True) as client:
        response = client.get(url)
        response.raise_for_status()

        # 保存视频
        with open(OUTPUT_PATH, 'wb') as f:
            f.write(response.content)

    print(f"[OK] Video saved to: {OUTPUT_PATH}")
    print(f"File size: {os.path.getsize(OUTPUT_PATH) / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    download_video()
