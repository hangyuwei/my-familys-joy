# -*- coding: utf-8 -*-
"""
使用 Gemini 生成角色参考图
"""

from google import genai
from google.genai.types import GenerateImagesConfig
import os
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# 添加父目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import API_KEY

OUTPUT_DIR = "d:/Project/mv/output/characters"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_su_xiaonuan():
    """生成女主角苏小暖的参考图"""

    prompt = """A photorealistic portrait of a beautiful 26-year-old Chinese woman named Su Xiaonuan. She is an elementary school teacher with a warm, gentle appearance.

Physical features:
- Oval face with soft, feminine features
- Almond-shaped eyes with double eyelids, warm brown iris, gentle gaze
- Natural eyebrows, slightly arched
- Small, straight nose
- Full lips with natural pink color, slight smile
- Medium-length black hair with soft waves, natural and effortless
- Fair, porcelain skin with healthy glow

She is wearing:
- A beige turtleneck sweater
- Small pearl stud earrings

Setting:
- Soft, warm natural lighting (golden hour)
- Simple, neutral background
- Professional portrait photography style

The image should look like a high-quality casting photo or character reference for a Chinese TV drama. Photorealistic, detailed, natural beauty without heavy makeup. 4K quality.

Style: Chinese romantic drama aesthetic, warm and approachable, natural and genuine."""

    print("Generating Su Xiaonuan character reference...")
    print(f"Prompt length: {len(prompt)} characters\n")

    client = genai.Client(api_key=API_KEY)

    try:
        response = client.models.generate_images(
            model="gemini-2.0-flash-preview-image-generation",
            prompt=prompt,
            config=GenerateImagesConfig(
                number_of_images=1,
                aspect_ratio="3:4",  # 竖版人像
            ),
        )

        print("Generation complete!")

        if response.generated_images:
            for i, img in enumerate(response.generated_images):
                print(f"\nImage {i+1}:")
                print(f"  Type: {type(img)}")

                # 检查可用的属性
                if hasattr(img, 'image') and img.image:
                    print(f"  Image URI: {img.image.uri if hasattr(img.image, 'uri') else 'N/A'}")

                    # 下载图片
                    if hasattr(img.image, 'uri') and img.image.uri:
                        output_path = os.path.join(OUTPUT_DIR, f"su_xiaonuan_reference_{i+1}.png")
                        download_image(img.image.uri, output_path)

                # 检查是否有 gcs_uri 或其他属性
                for attr in ['gcs_uri', 'uri', 'url', 'bytes', 'data']:
                    if hasattr(img, attr):
                        val = getattr(img, attr)
                        if val:
                            print(f"  {attr}: {val}")

        return response

    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return None


def download_image(uri: str, output_path: str):
    """下载图片"""
    import httpx

    url = f"{uri}&key={API_KEY}" if '?' in uri else f"{uri}?key={API_KEY}"

    with httpx.Client(timeout=60, follow_redirects=True) as client:
        response = client.get(url)
        response.raise_for_status()

        with open(output_path, 'wb') as f:
            f.write(response.content)

    print(f"  [OK] Image saved: {output_path}")
    print(f"  File size: {os.path.getsize(output_path) / 1024:.1f} KB")


if __name__ == "__main__":
    generate_su_xiaonuan()
