# -*- coding: utf-8 -*-
"""
《我家有喜》第一集 - 镜头 4-11 生成脚本 (强化写实版)
强调真人实拍风格，避免卡通感
"""

from google import genai
from google.genai.types import GenerateVideosConfig
import time
import os
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# 添加父目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import API_KEY

OUTPUT_DIR = "d:/Project/mv/output/videos"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_shot_4_11_realistic():
    """
    生成镜头 4-11: 两人对视 - 强化写实真人风格
    """

    # 强化写实风格的 Prompt
    prompt = """A photorealistic live-action film shot, not animated, not cartoon, not digital art.

SCENE: A real Chinese city park on a sunny Saturday morning. Real trees with natural green leaves, morning sunlight creating authentic dappled shadows on the ground. Real wooden park bench. Natural park atmosphere.

CHARACTERS - Real Chinese actors, not animated:
- Male (Lin Ziheng): A real 28-year-old Chinese man, average handsome, software engineer look. Short neat black hair, monolid eyes, light skin tone. Wearing a real light blue cotton button-up shirt, dark grey trousers. Natural, unstaged posture.

- Female (Su Xiaonuan): A real 26-year-old Chinese woman, naturally pretty, elementary school teacher look. Black hair with natural soft waves past shoulders, double eyelids, warm smile. Wearing a real beige knit sweater, blue jeans. Genuine, warm expression.

- An orange tabby cat: A real domestic cat, slightly chubby, orange striped fur, sitting at their feet.

ACTION: The man and woman stand facing each other in the park. They make eye contact for the first time. Natural, subtle romantic tension. The camera slowly moves closer. Real human emotions, real expressions, authentic body language. No exaggerated movements.

STYLE REQUIREMENTS:
- Live-action film, shot on real camera (Canon/ARRI)
- Photorealistic, 100% real-looking humans
- Natural lighting, no artificial look
- Chinese TV drama aesthetic (like "The First Half of My Life" or "Ode to Joy")
- Cinematic color grading, warm tones
- 4K resolution, shallow depth of field

DO NOT: cartoon, anime, 3D animation, digital art, illustration, painting, stylized, exaggerated features, fake-looking skin, plastic appearance."""

    print("=" * 60)
    print("Shot 4-11: Eye Contact (PHOTOREALISTIC VERSION)")
    print("=" * 60)
    print("\nSubmitting request to Veo 3.1...")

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

        print(f"Task ID: {operation.name}")
        print("Generating (this may take 1-2 minutes)...\n")

        start_time = time.time()
        max_retries = 60
        retry_count = 0

        while not operation.done and retry_count < max_retries:
            elapsed = time.time() - start_time
            print(f"[{int(elapsed)}s] Generating...")
            time.sleep(20)

            try:
                operation = client.operations.get(operation)
            except Exception:
                retry_count += 1
                continue

        elapsed = time.time() - start_time

        if not operation.done:
            print(f"[TIMEOUT] Check manually: {operation.name}")
            return None

        print(f"\n[DONE] Total time: {int(elapsed)}s")

        # 获取视频
        if operation.response and operation.response.generated_videos:
            video = operation.response.generated_videos[0]
            if hasattr(video, 'video') and video.video and hasattr(video.video, 'uri'):
                uri = video.video.uri
                print(f"\nVideo URI: {uri}")

                # 下载视频
                output_path = os.path.join(OUTPUT_DIR, "shot_4-11_eye_contact_v2_realistic.mp4")
                download_video(uri, output_path)

                return output_path

        print("[ERROR] No video generated")
        return None

    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        return None


def download_video(uri: str, output_path: str):
    """下载视频"""
    import httpx

    print(f"\nDownloading to: {output_path}")
    url = f"{uri}&key={API_KEY}" if '?' in uri else f"{uri}?key={API_KEY}"

    with httpx.Client(timeout=180, follow_redirects=True) as client:
        response = client.get(url)
        response.raise_for_status()

        with open(output_path, 'wb') as f:
            f.write(response.content)

    print(f"[OK] Saved: {output_path}")
    print(f"Size: {os.path.getsize(output_path) / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    result = generate_shot_4_11_realistic()
    if result:
        print(f"\n=== SUCCESS ===")
        print(f"Video: {result}")
