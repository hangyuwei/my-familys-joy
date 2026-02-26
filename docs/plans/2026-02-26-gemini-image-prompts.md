# 《我家有喜》第一集 - Gemini 图像生成 Prompt

> 用于 Gemini API (gemini-3-pro-image-preview) 生成角色三面图、场景图、分镜首尾帧
> 日期：2026-02-26

---

## 一、生图内容清单

### 1. 角色三面图（8个角色）

| 序号 | 角色 | 用途 |
|------|------|------|
| R1 | 林子恒（男主角） | 角色一致性参考 |
| R2 | 苏小暖（女主角） | 角色一致性参考 |
| R3 | 周可可（闺蜜） | 角色一致性参考 |
| R4 | 林母（王秀兰） | 角色一致性参考 |
| R5 | 林奶奶 | 角色一致性参考 |
| R6 | 林小雨（妹妹） | 角色一致性参考 |
| R7 | 王阿姨（邻居） | 角色一致性参考 |
| R8 | 馒头（橘猫） | 角色一致性参考 |

### 2. 场景设定图（5个场景）

| 序号 | 场景 | 用途 |
|------|------|------|
| S1 | 林家客厅 | 场景参考 |
| S2 | 公园相亲角 | 场景参考 |
| S3 | 公园长椅/花丛 | 场景参考 |
| S4 | 路边馄饨摊 | 场景参考 |
| S5 | 公园出口 | 场景参考 |

### 3. 关键镜头首尾帧（6组高光镜头）

| 序号 | 镜号 | 内容 | 首帧 | 尾帧 |
|------|------|------|------|------|
| K1 | 4-11 | 两人对视 | ✅ | ✅ |
| K2 | 5-07 | 子恒学猫叫 | ✅ | ✅ |
| K3 | 5-13 | 两人并排蹲着 | ✅ | ✅ |
| K4 | 6-13 | 馄饨摊对视 | ✅ | ✅ |
| K5 | 7-07 | 子恒抱馒头微笑 | ✅ | ✅ |
| K6 | 7-08 | 子恒微笑定格 | ✅ | ✅ |

---

## 二、角色三面图 Prompt

### R1: 林子恒（男主角）三面图

```
角色设定：
- 28岁中国男性，程序员
- 178cm，偏瘦但健康
- 长方脸，下颌线清晰
- 单眼皮或内双，眼神清澈略带疲惫
- 黑色短发，偏分
- 健康小麦色肤色

穿着（第1集相亲）：
- 浅蓝色衬衫
- 深灰色休闲裤
- 白色运动鞋

---

【Gemini Prompt - 三面图】

A character reference sheet showing a 28-year-old Chinese man named Lin Ziheng in three views: front view, side view (profile), and back view. He is a software engineer with a tall slim build (178cm), rectangular face with defined jawline, monolid eyes with a clear but slightly tired gaze, natural black eyebrows, straight nose, thin lips. Short black hair with side parting, neat and clean. Healthy wheat skin tone, slightly pale. He is wearing a light blue button-up shirt, dark grey casual trousers, white sneakers. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look natural, approachable, not overly posed. Style reference: Chinese drama character posters, realistic portrait photography.

Negative prompt: anime, cartoon, illustration, heavy makeup, feminine features, oversized body, muscular, glasses, beard, mustache, messy hair, fantasy, sci-fi, costume.
```

---

### R2: 苏小暖（女主角）三面图

```
角色设定：
- 26岁中国女性，小学语文老师
- 165cm，匀称偏瘦，气质温婉
- 鹅蛋脸，线条柔和
- 杏眼，双眼皮，眼神温柔有光
- 自然弯眉，淡棕色
- 黑色中长发，微卷
- 白皙透亮肤色

穿着（第1集相亲）：
- 米色高领针织衫
- 浅蓝色高腰牛仔裤
- 白色平底鞋
- 小巧珍珠耳钉

---

【Gemini Prompt - 三面图】

A character reference sheet showing a 26-year-old Chinese woman named Su Xiaonuan in three views: front view, side view (profile), and back view. She is an elementary school teacher with a slim elegant figure (165cm), oval face with soft features. Almond-shaped eyes with double eyelids, round and gentle gaze, naturally bright. Light brown arched eyebrows. Small and straight nose. Full lips with natural pink tone. Medium-length black hair with soft waves, worn down. Fair skin with healthy glow. She is wearing a beige turtleneck sweater, light blue high-waisted jeans, white flats. Small pearl stud earrings. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look natural, warm, approachable, with a gentle smile. Style reference: Chinese drama character posters, realistic portrait photography.

Negative prompt: anime, cartoon, illustration, heavy makeup, dramatic contouring, false eyelashes, revealing clothes, high fashion, edgy style, messy hair.
```

---

### R3: 周可可（闺蜜）三面图

```
角色设定：
- 27岁中国女性，HR经理
- 168cm，高挑有气场
- 小V脸，五官立体
- 大眼睛，双眼皮，眼神精明有神
- 黑色齐肩短发，有层次感
- 白皙肤色

穿着：
- 黑色西装外套
- 白色内搭
- 时尚干练

---

【Gemini Prompt - 三面图】

A character reference sheet showing a 27-year-old Chinese woman named Zhou Keke in three views: front view, side view (profile), and back view. She is an HR manager with a tall confident figure (168cm), small V-shaped face with defined features. Large eyes with double eyelids, sharp and spirited gaze. Slightly thick arched eyebrows with personality. Well-defined lips. Shoulder-length black hair with layers, stylish cut. Fair skin. She is wearing a black blazer over a white top, dark jeans or trousers. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look confident, stylish, professional. Style reference: Chinese drama character posters, realistic portrait photography.

Negative prompt: anime, cartoon, illustration, heavy makeup, dramatic look, oversized features, long hair, casual wear.
```

---

### R4: 林母（王秀兰）三面图

```
角色设定：
- 60岁中国女性，退休护士
- 162cm，微胖慈祥
- 圆脸，有福相
- 慈眉善目，眼角有细纹
- 黑色短发烫卷
- 健康自然肤色

穿着：
- 舒适的居家服
- 或碎花上衣

---

【Gemini Prompt - 三面图】

A character reference sheet showing a 60-year-old Chinese woman named Wang Xiulan (the mother) in three views: front view, side view (profile), and back view. She is a retired nurse with a slightly plump and kind-looking figure (162cm). Round face with warm features. Kind eyes with laugh lines at corners. Black short hair permed in soft curls, neat home style. Healthy natural skin tone. She is wearing a comfortable home outfit, a floral or solid color top, casual trousers. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look warm, motherly, kind. Style reference: Chinese drama character posters, realistic portrait photography.

Negative prompt: anime, cartoon, illustration, elderly makeup, dramatic features, formal wear, young appearance.
```

---

### R5: 林奶奶三面图

```
角色设定：
- 85岁中国老太太
- 155cm，瘦小但精神
- 瘦小脸，满是皱纹但笑容可掬
- 灰白短发，整齐
- 老年肤色，精神好

穿着：
- 彩色针织开衫
- 舒适居家服

---

【Gemini Prompt - 三面图】

A character reference sheet showing an 85-year-old Chinese grandmother in three views: front view, side view (profile), and back view. She is thin but spirited (155cm). Small face with many wrinkles but a warm smile. Bright eyes despite age. Grey-white short hair, neat and tidy. Elderly skin tone but healthy look. She is wearing a colorful knit cardigan, comfortable home clothes. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look warm, humorous, energetic, always smiling. Style reference: Chinese drama character posters, realistic portrait photography.

Negative prompt: anime, cartoon, illustration, sickly, sad expression, formal wear, young appearance.
```

---

### R6: 林小雨（妹妹）三面图

```
角色设定：
- 26岁中国女性，自由职业/插画师
- 163cm，瘦小活泼
- 小圆脸，娃娃脸
- 大眼睛，很有神
- 黑色长发，常扎丸子头
- 白皙肤色

穿着：
- oversize睡衣或休闲装
- 凌乱随性

---

【Gemini Prompt - 三面图】

A character reference sheet showing a 26-year-old Chinese woman named Lin Xiaoyu (the younger sister) in three views: front view, side view (profile), and back view. She is a freelance illustrator with a petite and lively figure (163cm). Round face with youthful features. Large expressive eyes. Long black hair often styled in a messy bun or ponytail (show both down hair and bun style). Fair skin. She is wearing oversized casual home clothes, pajamas or loungewear. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look playful, mischievous, energetic. Style reference: Chinese drama character posters, realistic portrait photography.

Negative prompt: anime, cartoon, illustration, heavy makeup, formal wear, professional look, neat hair.
```

---

### R7: 王阿姨（邻居）三面图

```
角色设定：
- 55岁中国女性，退休/社区志愿者
- 160cm，中等体型
- 圆脸，热情爱笑
- 黑色短发烫卷
- 健康肤色

穿着：
- 鲜艳碎花衣服
- 热情大方

---

【Gemini Prompt - 三面图】

A character reference sheet showing a 55-year-old Chinese woman named Wang Ayi (the neighbor) in three views: front view, side view (profile), and back view. She is a retired community volunteer with a medium build (160cm). Round face with enthusiastic expression. Short black hair permed in curls. Healthy skin tone. She is wearing a colorful floral pattern outfit, bright and cheerful. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look warm, outgoing, enthusiastic. Style reference: Chinese drama character posters, realistic portrait photography.

Negative prompt: anime, cartoon, illustration, sad expression, formal wear, plain clothes.
```

---

### R8: 馒头（橘猫）多角度图

```
角色设定：
- 3岁中华田园猫（橘猫）
- 微胖，圆滚滚
- 橘色虎斑纹，腹部偏白
- 黄色/琥珀色圆眼睛
- 中等大小耳朵，耳尖有小簇毛
- 粗长尾巴，橘色条纹

表情：
- 经常一脸"鄙视"
- 蹭人时很粘人
- 打哈欠很可爱

---

【Gemini Prompt - 多角度图】

A character reference sheet showing an orange tabby cat named Mantou in multiple views: front view, side view (profile), back view, and three-quarter view. The cat is 3 years old, chubby and round-faced, typical orange cat body type. Orange tiger stripe fur with white belly. Round yellow/amber eyes. Medium-sized ears with small tufts at tips. Thick long tail with orange stripes. The cat should be shown in different poses: sitting, standing, lying down. Different expressions: curious, content, slightly judgmental look. The image should be in a realistic photography style, like a pet photography reference. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The cat should look adorable, fluffy, healthy.

Negative prompt: cartoon, illustration, thin cat, aggressive expression, scary, sickly, dirty, long hair, Siamese.
```

---

## 三、场景设定图 Prompt

### S1: 林家客厅

```
【Gemini Prompt】

A wide shot of a cozy Chinese middle-class family living room, morning scene, 8:30 AM. About 25-30 square meters, light beige walls, wooden floor. L-shaped dark grey fabric sofa with colorful throw pillows. Coffee table with fruit bowl and remote control. TV cabinet with TV, router, and potted plants. Family photos on the wall. Balcony visible with drying clothes. Morning sunlight streaming through white/beige curtains, creating soft diffused light with gentle light spots on floor. Warm yellow color tone, homey atmosphere. Breakfast items visible on dining table in background. Realistic photography style, interior design photography. Wide angle lens, natural lighting. High quality, detailed, photorealistic. Style reference: Chinese home drama sets, warm family environments.

Negative prompt: anime, cartoon, illustration, luxurious, modern minimalist, empty room, messy, dark, night scene, western style.
```

---

### S2: 公园相亲角

```
【Gemini Prompt】

A wide establishing shot of a Chinese public park matchmaking corner on a Saturday morning, 10:00 AM. Large trees with matchmaking signs hanging from branches - red paper signs with handwritten text. Resume papers (A4 size) spread on the ground, held down by small rocks or plastic bags. Several park benches. Crowded with elderly Chinese people in groups, chatting animatedly. Flower beds and lawns in background. Morning sunlight filtering through tree leaves, creating dappled light and shadow patterns on the ground. Green trees and grass as main color, red matchmaking signs as accents, blue sky background. Warm and bustling atmosphere. Realistic photography style, documentary style, street photography aesthetic. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, empty park, night scene, rainy day, indoor setting, western park, no people.
```

---

### S3: 公园长椅/花丛

```
【Gemini Prompt】

A wooden park bench beside a flower bush, late morning scene, 10:40 AM. Under large trees with sunlight filtering through leaves, creating dappled light and shadow patterns on the bench and ground. Flower bush about waist-high, pink and white flowers (roses or cosmos), lush green leaves. Wooden bench showing some age, can seat 2-3 people, simple design. Park path visible in soft focus background. Romantic and intimate atmosphere, natural setting, cinematic look. Green as main color with pink/white flower accents, warm yellow sunlight spots. Realistic photography style, romantic film still aesthetic, shallow depth of field. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, crowded, urban setting, night scene, rainy day, artificial flowers, modern bench.
```

---

### S4: 路边馄饨摊

```
【Gemini Prompt】

A small Chinese street food wonton stall in a narrow alleyway, noon time, 11:30 AM. Old but clean setup with 3-4 folding tables and plastic stools. Large iron pot steaming with hot wontons being cooked, white steam rising into the air. Simple awning providing shade. Condiment station with cilantro, green onions, chili oil, vinegar visible. Simple menu board on wall. Old residential buildings in background, weathered ground, parked electric bikes. Midday sun filtered by surrounding buildings and awning, soft diffused light with steam creating visible light rays. Warm color tone, yellow lighting and wooden furniture, white wontons and green cilantro accents. Authentic, bustling street atmosphere. Realistic photography style, street photography, documentary aesthetic. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, modern restaurant, clean fancy interior, night scene, empty stall, western food.
```

---

### S5: 公园出口

```
【Gemini Prompt】

The main exit of a Chinese city park, noon time, 12:00 PM. Stone arch gate or iron gate with park name plaque in Chinese characters. Green landscaping on both sides with bushes and small trees. City street visible in soft focus background. Park directional sign, trash bin at entrance. A few people visible walking in and out. Bright midday sunlight, clear shadows on ground, well-lit scene with clear silhouettes. Bright daylight color tone, green trees and blue sky, grey urban background. Optimistic and hopeful atmosphere. Realistic photography style, cinematic look. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, night scene, rainy day, crowded, indoor setting, western style gate.
```

---

## 四、关键镜头首尾帧 Prompt

### K1: 镜头4-11 两人对视

#### 首帧

```
【Gemini Prompt - Start Frame】

A medium two-shot of Lin Ziheng and Su Xiaonuan facing each other in a park setting. Ziheng (28-year-old Chinese man, light blue button-up shirt, dark grey trousers, short black hair with side parting, monolid eyes, rectangular face) has just walked up to Xiaonuan. Xiaonuan (26-year-old Chinese woman, beige turtleneck sweater, light blue high-waisted jeans, medium-length black hair with soft waves, oval face, almond-shaped eyes with double eyelids, gentle smile) is looking at him with curiosity. They are about an arm's length apart. An orange tabby cat is at their feet. Dappled sunlight through tree leaves creates a romantic atmosphere. Green foliage background, softly blurred. The moment just before they make eye contact. Realistic photography style, romantic film still. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, harsh lighting, cold tones, nervous expressions.
```

#### 尾帧

```
【Gemini Prompt - End Frame】

A close two-shot of Lin Ziheng and Su Xiaonuan looking into each other's eyes, the moment of "love at first sight". The camera has pushed in closer, now framing both faces in a tighter composition. Ziheng's expression has softened from awkward to subtly hopeful. Xiaonuan's eyes show a spark of recognition and interest. Soft, warm dappled sunlight on their faces, creating a dreamy romantic glow. The orange tabby cat is visible in the soft foreground at their feet. Green foliage background, very soft bokeh. Their eye contact is maintained, creating an intimate, romantic moment. Realistic photography style, cinematic love scene, shallow depth of field. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, harsh lighting, cold tones, nervousness, awkward expressions.
```

---

### K2: 镜头5-07 子恒学猫叫

#### 首帧

```
【Gemini Prompt - Start Frame】

Close-up of Lin Ziheng crouching down next to a flower bush in a park. He is in a squatting position, knees bent, hands resting on his knees. His expression is serious and concentrated, as if he's about to perform an important task. Light blue shirt slightly rumpled from crouching. Bright morning sunlight, garden setting with waist-high pink and white flowers and lush green leaves in the background. His face shows determination and focus. Realistic photography style. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, confident, smooth, cool, standing.
```

#### 尾帧

```
【Gemini Prompt - End Frame】

Close-up of Lin Ziheng making a "meow" face, his mouth open in the shape of calling a cat. His expression is earnest but slightly ridiculous, the comedic contrast between his serious effort and the silly action. He has just finished his cat call and is looking into the flower bush with hopeful anticipation. Light blue shirt, morning sunlight on his face. Pink and white flowers in the soft background. His innocent, genuine effort makes the moment both funny and endearing. Realistic photography style, comedic close-up. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, confident, smooth, cool, laughing.
```

---

### K3: 镜头5-13 两人并排蹲着

#### 首帧

```
【Gemini Prompt - Start Frame】

Medium shot of Lin Ziheng and Su Xiaonuan crouching side by side next to a flower bush. An orange tabby cat (Mantou) sits between them. Ziheng (light blue shirt) is on the left, Xiaonuan (beige sweater, light blue jeans) is on the right. Both are in relaxed squatting positions. Beautiful dappled sunlight filters through tree leaves above. Pink and white flowers in the background. The composition is warm and intimate. They are looking at the cat with gentle expressions. Realistic photography style. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, cold lighting, tense, awkward, standing.
```

#### 尾帧

```
【Gemini Prompt - End Frame】

Medium shot of Lin Ziheng and Su Xiaonuan crouching side by side, now looking at each other with warm smiles. The orange tabby cat has yawned and is looking sleepy between them. Golden dappled sunlight creates moving light patterns on them. Both have reached out to pet the cat, their hands almost touching. The scene captures a perfect moment of connection - two people brought together by a cat, sharing genuine joy. Warm, romantic, hopeful atmosphere. The emotional heart of the episode. Realistic photography style, romantic comedy aesthetic. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, cold lighting, tense, awkward, sad.
```

---

### K4: 镜头6-13 馄饨摊对视

#### 首帧

```
【Gemini Prompt - Start Frame】

Two-shot of Su Xiaonuan and Lin Ziheng sitting at a small folding table at a Chinese street food wonton stall. Xiaonuan on the left (beige sweater), Ziheng on the right (light blue shirt). Bowls of steaming wontons in front of them. The orange tabby cat is visible at their feet in the foreground. Warm, cozy lighting from the stall's ambient light and filtered midday sun. Background shows the bustling food stall with steam rising from the large pot. They are about to look up and make eye contact. Realistic photography style. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, cold, tense, awkward, indoor restaurant.
```

#### 尾帧

```
【Gemini Prompt - End Frame】

Two-shot of Su Xiaonuan and Lin Ziheng at the wonton stall, now looking into each other's eyes with mutual interest and growing affection. Xiaonuan's expression has softened with a warm smile. Ziheng's eyes show genuine warmth. Steam from the wontons creates a soft, romantic atmosphere between them. Warm ambient light, golden tones. The moment solidifies their connection. Cozy, hopeful atmosphere. Realistic photography style, romantic comedy aesthetic. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, cold, tense, awkward, sad.
```

---

### K5: 镜头7-07 子恒抱馒头微笑

#### 首帧

```
【Gemini Prompt - Start Frame】

Medium shot of Lin Ziheng standing at the park exit, holding the orange tabby cat (Mantou) in his arms. Bright midday sunlight creates a warm atmosphere. He is looking in the direction where Xiaonuan just walked away (her figure visible but out of focus in the background). His expression is a gentle, contented smile. The cat looks comfortable in his arms. Light blue shirt, neat appearance. Park gate visible in soft background. Realistic photography style. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, sad, cold, dark, indoor.
```

#### 尾帧

```
【Gemini Prompt - End Frame】

Medium shot of Lin Ziheng at the park exit, holding the orange tabby cat, now with a warmer, more hopeful smile. He has just whispered to the cat and looks up with quiet happiness. The cat meows softly. Bright midday sun, warm golden tones. His expression shows the quiet happiness of someone who has just experienced the beginning of something special. Perfect ending frame for the episode. Hopeful, optimistic atmosphere. Realistic photography style, romantic comedy ending. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, sad, cold, dark, crying.
```

---

### K6: 镜头7-08 子恒微笑定格

#### 首帧

```
【Gemini Prompt - Start Frame】

Close-up of Lin Ziheng's face, a gentle smile on his lips. His monolid eyes are soft and warm, reflecting the happiness of the day's unexpected encounter. Bright midday sunlight creates a warm glow on his features. Light blue shirt collar visible at the bottom of frame. Background is completely blurred, focusing entirely on his expression. He is looking slightly off-camera, as if watching someone leave. Realistic photography style. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, sad, emotional, crying, serious.
```

#### 尾帧

```
【Gemini Prompt - End Frame】

Close-up of Lin Ziheng's face, now with a fuller, more contented smile. The image has a slightly dreamy, poetic quality - as if capturing a freeze frame moment. Warm golden sunlight on his face. His eyes show hope and quiet anticipation. This is the final frame of the episode - a poetic ending. Soft, warm, hopeful atmosphere. Realistic photography style, freeze frame ending, cinematic. High quality, detailed, photorealistic.

Negative prompt: anime, cartoon, illustration, sad, emotional, crying, serious, laughing.
```

---

## 五、Gemini API 调用示例

### Python 代码

```python
import google.generativeai as genai
import base64
from PIL import Image
import io

# 配置 API
genai.configure(api_key="YOUR_API_KEY")

# 使用 gemini-3-pro-image-preview 模型
model = genai.GenerativeModel('gemini-3-pro-image-preview')

def generate_image(prompt: str, negative_prompt: str = "", save_path: str = "output.png"):
    """
    使用 Gemini 生成图像

    Args:
        prompt: 正向提示词
        negative_prompt: 负向提示词
        save_path: 保存路径
    """
    full_prompt = f"""
    {prompt}

    Please generate a photorealistic image based on the above description.

    Negative prompts to avoid: {negative_prompt}
    """

    response = model.generate_content(full_prompt)

    # 保存图像
    if response.candidates and response.candidates[0].content.parts:
        for part in response.candidates[0].content.parts:
            if hasattr(part, 'inline_data'):
                image_data = base64.b64decode(part.inline_data.data)
                image = Image.open(io.BytesIO(image_data))
                image.save(save_path)
                print(f"Image saved to: {save_path}")
                return image

    return None

# 示例：生成林子恒三面图
if __name__ == "__main__":
    prompt = """A character reference sheet showing a 28-year-old Chinese man named Lin Ziheng in three views: front view, side view (profile), and back view. He is a software engineer with a tall slim build (178cm), rectangular face with defined jawline, monolid eyes with a clear but slightly tired gaze, natural black eyebrows, straight nose, thin lips. Short black hair with side parting, neat and clean. Healthy wheat skin tone, slightly pale. He is wearing a light blue button-up shirt, dark grey casual trousers, white sneakers. The image should be in a realistic photography style, like a casting photo or character reference for film production. Clean white or light grey background. Professional studio lighting. High quality, detailed, photorealistic. Each view should be clearly labeled. The character should look natural, approachable, not overly posed. Style reference: Chinese drama character posters, realistic portrait photography."""

    negative = "anime, cartoon, illustration, heavy makeup, feminine features, oversized body, muscular, glasses, beard, mustache, messy hair, fantasy, sci-fi, costume"

    generate_image(prompt, negative, "output/lin_ziheng_reference.png")
```

---

## 六、生图顺序建议

### 阶段1：角色参考图（优先级最高）

```
顺序：R1 → R2 → R3 → R4 → R5 → R6 → R7 → R8
原因：所有分镜帧都需要参考角色图保持一致性
```

### 阶段2：场景设定图

```
顺序：S1 → S2 → S3 → S4 → S5
原因：分镜帧需要场景作为背景
```

### 阶段3：关键镜头首尾帧

```
顺序：K1首帧 → K1尾帧 → K2首帧 → K2尾帧 → ...
原因：用于 Seedance 2.0 视频生成
```

---

## 七、文件命名规范

```
角色参考图：
- R1_lin_ziheng_reference.png
- R2_su_xiaonuan_reference.png
- R3_zhou_keke_reference.png
- R4_lin_mother_reference.png
- R5_lin_grandma_reference.png
- R6_lin_xiaoyu_reference.png
- R7_wang_ayi_reference.png
- R8_mantou_cat_reference.png

场景设定图：
- S1_lin_home_living_room.png
- S2_park_matchmaking_corner.png
- S3_park_bench_flowers.png
- S4_street_wonton_stall.png
- S5_park_exit.png

分镜首尾帧：
- K1_shot4-11_start.png
- K1_shot4-11_end.png
- K2_shot5-07_start.png
- K2_shot5-07_end.png
- K3_shot5-13_start.png
- K3_shot5-13_end.png
- K4_shot6-13_start.png
- K4_shot6-13_end.png
- K5_shot7-07_start.png
- K5_shot7-07_end.png
- K6_shot7-08_start.png
- K6_shot7-08_end.png
```

---

*Prompt 文档 - 2026-02-26*
