# -*- coding: utf-8 -*-
"""
《我家有喜》第一集 - 镜头 4-11 生成脚本
使用 Veo 3.1 API 生成"两人对视"高光镜头
"""

from google import genai
from google.genai.types import GenerateVideosConfig
import time
import os
import sys

# 设置输出编码
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# 添加父目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import API_KEY

# 输出目录
OUTPUT_DIR = "d:/Project/mv/output/videos"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_shot_4_11():
    """
    生成镜头 4-11: 两人对视（初见心动）
    """

    # 视频生成 Prompt
    prompt = """Cinematic video shot: Two-shot with slow push in

SCENE: A beautiful park setting under large trees, morning sunlight filtering through leaves creating dappled romantic light patterns on the ground. An adorable orange tabby cat is sitting at their feet.

CHARACTERS:
- Lin Ziheng: A 28-year-old Chinese man, software engineer, tall slim build, rectangular face with defined jawline, monolid eyes, short black hair with side parting. Wearing a light blue button-up shirt, dark grey casual trousers. His expression shifts from awkward to subtly softened as he looks at her.

- Su Xiaonuan: A 26-year-old Chinese woman, elementary school teacher, slim elegant figure, oval face with soft features, almond-shaped eyes with double eyelids, gentle warm gaze, medium-length black hair with soft waves. Wearing a beige turtleneck sweater, light blue high-waisted jeans. Her eyes show a spark of recognition and interest.

ACTION: The two characters stand facing each other, about an arm's length apart. They look into each other's eyes for the first time - the moment of "love at first sight". The camera slowly pushes in, closing the distance between the audience and the characters. Their eye contact is maintained, creating an intimate, romantic moment. The orange tabby cat rubs affectionately against their legs in the foreground. Time seems to slow down. Subtle but palpable chemistry.

MOOD: Romantic, intimate, hopeful, dreamy, warm, "love at first sight", heart-fluttering.

CAMERA: Slow push in from medium two-shot to close two-shot, shallow depth of field, smooth movement.

STYLE: Realistic photography, Chinese romantic drama aesthetic, soft dappled sunlight, golden warm tones, dreamy atmosphere, cinematic love scene, beautiful bokeh background.

Quality: High quality, detailed, photorealistic, 4K resolution, cinematic color grading.
"""

    print("=" * 60)
    print("My Family's Joy - Episode 1 - Shot 4-11")
    print("Scene: Eye Contact (Love at First Sight)")
    print("=" * 60)
    print("\nInitializing Veo 3.1 API...")

    # 初始化客户端
    client = genai.Client(api_key=API_KEY)

    print("Submitting video generation request...")
    print(f"Prompt length: {len(prompt)} characters\n")

    try:
        # 生成视频
        operation = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt=prompt,
            config=GenerateVideosConfig(
                aspect_ratio="16:9",  # 横屏
                person_generation="allow_all",  # 允许生成人物
            ),
        )

        operation_name = operation.name
        print(f"Task submitted! Operation ID: {operation_name}")
        print("Generating video, please wait...\n")

        # 等待生成完成
        start_time = time.time()
        max_retries = 60
        retry_count = 0

        while not operation.done and retry_count < max_retries:
            elapsed = time.time() - start_time
            print(f"[{int(elapsed)}s] Video generating... (retry {retry_count + 1})")
            time.sleep(20)

            try:
                operation = client.operations.get(operation)
            except Exception as e:
                print(f"Network error, retrying...")
                retry_count += 1
                continue

        elapsed = time.time() - start_time

        if not operation.done:
            print(f"\n[TIMEOUT] Max retries reached.")
            print(f"Operation ID: {operation_name}")
            return None

        print(f"\n[OK] Generation complete! Total time: {int(elapsed)}s")

        # 打印完整的响应结构
        print("\n--- Response Structure ---")
        print(f"Operation done: {operation.done}")
        print(f"Operation response: {operation.response}")

        if operation.response:
            print(f"\nResponse type: {type(operation.response)}")
            print(f"Response dict: {operation.response.model_dump() if hasattr(operation.response, 'model_dump') else 'N/A'}")

            # 检查 generated_videos
            if hasattr(operation.response, 'generated_videos'):
                videos = operation.response.generated_videos
                print(f"\nGenerated videos count: {len(videos) if videos else 0}")

                if videos:
                    for i, video in enumerate(videos):
                        print(f"\nVideo {i+1}:")
                        print(f"  Type: {type(video)}")
                        print(f"  Attributes: {dir(video)}")
                        print(f"  Dict: {video.model_dump() if hasattr(video, 'model_dump') else 'N/A'}")

                        # 尝试不同的属性名
                        for attr in ['video', 'file', 'uri', 'url', 'content', 'data']:
                            if hasattr(video, attr):
                                print(f"  {attr}: {getattr(video, attr)}")

        # 尝试保存视频
        output_path = os.path.join(OUTPUT_DIR, "shot_4-11_eye_contact.mp4")
        print(f"\nOutput path: {output_path}")

        return operation

    except Exception as e:
        print(f"[ERROR] Generation failed: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    result = generate_shot_4_11()
    print("\n=== Script completed ===")
