# -*- coding: utf-8 -*-
"""
调试版本 - 检查 Veo 3.1 响应详情
"""

from google import genai
from google.genai.types import GenerateVideosConfig
import time
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# 添加父目录到路径
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import API_KEY

def test_generation():
    """测试生成并打印完整响应"""

    # 简化的 Prompt
    prompt = """A photorealistic live-action shot of a young Chinese couple (man and woman in their late 20s) standing in a park, making eye contact. Morning sunlight through trees. The man wears a light blue shirt, the woman wears a beige sweater. Natural romantic atmosphere. Film quality, not animated."""

    print("Testing Veo 3.1 with simplified prompt...\n")

    client = genai.Client(api_key=API_KEY)

    try:
        operation = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt=prompt,
            config=GenerateVideosConfig(
                aspect_ratio="16:9",
                person_generation="allow_all",
            ),
        )

        print(f"Operation: {operation.name}")
        print(f"Done: {operation.done}")

        # 等待完成
        while not operation.done:
            time.sleep(15)
            operation = client.operations.get(operation)
            print(f"Waiting... done={operation.done}")

        print("\n=== FULL RESPONSE ===")
        print(f"Operation: {operation}")
        print(f"Response: {operation.response}")
        print(f"Response type: {type(operation.response)}")

        if operation.response:
            print(f"\nGenerated videos: {len(operation.response.generated_videos) if operation.response.generated_videos else 0}")
            print(f"RAI filtered count: {operation.response.rai_media_filtered_count}")
            print(f"RAI filtered reasons: {operation.response.rai_media_filtered_reasons}")

            if operation.response.generated_videos:
                for i, v in enumerate(operation.response.generated_videos):
                    print(f"\nVideo {i}: {v}")

            # 打印完整响应
            print(f"\nFull response dict:")
            print(operation.response.model_dump())

        return operation

    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    test_generation()
