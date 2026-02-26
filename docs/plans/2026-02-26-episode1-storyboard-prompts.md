# 《我家有喜》第一集分镜脚本与 Seedance 2.0 Prompt

> 详细分镜脚本与 AI 视频生成提示词
> 日期：2026-02-26

---

## 一、项目概览

| 项目 | 内容 |
|------|------|
| **剧名** | 《我家有喜》 |
| **集数** | 第一集《初见·相亲翻车记》 |
| **时长** | 约6分钟（360秒） |
| **镜头数** | 52个关键镜头 |
| **风格** | 写实影视风，温馨轻喜剧 |

---

## 二、Seedance 2.0 Prompt 结构

```
【Start Frame】首帧描述
- 画面的起始状态
- 人物位置、姿势、表情
- 环境、光线

【Middle Action】中间动作
- 人物如何移动
- 表情如何变化
- 镜头如何运动
- 动作的速度和节奏

【End Frame】尾帧描述
- 画面的结束状态
- 最终的人物位置、姿势、表情
- 与下一镜头的衔接

【Technical】技术参数
- 镜头类型、景别
- 光线、色调
- 风格关键词
- Negative prompts
```

---

## 三、场景1：林家早晨（0:00-0:45）

### 镜头 1-01：晨光空镜

```
镜号: 1-01
时长: 5秒
景别: 远景→缓慢推进
内容: 晨光透过窗帘的空镜

【Start Frame】
Early morning scene, 8:30 AM. White/beige curtains in a Chinese home,
soft golden morning sunlight streaming through the window.
The curtains gently swaying in the breeze.
No people visible, peaceful and quiet atmosphere.
Warm yellow color tone, soft diffused light.

【Middle Action】
The curtains continue to sway gently in the morning breeze.
Sunlight slowly shifts across the frame, creating subtle light patterns.
The camera slowly pushes forward, getting closer to the curtains.
Movement is gentle and dreamy, establishing a peaceful morning mood.

【End Frame】
The camera has moved closer to the curtains,
sunlight now filling more of the frame.
The warm golden light creates a cozy, welcoming atmosphere.
Ready to transition to the living room scene.

【Technical】
Style: realistic photography, cinematic, dreamlike morning atmosphere.
Camera: slow push in, wide angle to medium shot.
Lighting: soft diffused morning light, golden hour tones.
Duration: 5 seconds. Frame rate: 24fps.
Negative: anime, cartoon, illustration, harsh lighting, people, night scene.
```

### 镜头 1-02：客厅全景

```
镜号: 1-02
时长: 4秒
景别: 远景
内容: 林家客厅全景，阳光洒入，林奶奶在沙发上

【Start Frame】
Wide shot of a cozy Chinese middle-class living room, morning scene.
Light beige walls, wooden floor, L-shaped dark grey fabric sofa.
Family photos on wall, TV cabinet with potted plants.
Morning sunlight streaming through curtains, creating warm atmosphere.
An elderly grandmother (85 years old, grey-white short hair, colorful cardigan)
sitting on the sofa, looking at her phone.
An orange tabby cat lying at her feet.

【Middle Action】
The grandmother scrolls through her phone, occasionally smiling.
The cat shifts position slightly, stretching.
Sunlight patterns slowly move across the floor.
Natural, peaceful morning activity.

【End Frame】
The living room scene is established, warm and homey.
Ready for family members to enter.

【Technical】
Style: realistic photography, Chinese home drama aesthetic.
Camera: static wide shot.
Lighting: soft morning light through curtains, warm tones.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, messy, dark, modern minimalist.
```

### 镜头 1-03：林奶奶刷手机笑出声

```
镜号: 1-03
时长: 3秒
景别: 中景
内容: 林奶奶专注看手机，然后笑出声

【Start Frame】
An 85-year-old Chinese grandmother sitting on a grey fabric sofa
in a cozy living room. She is looking down at her smartphone intently,
holding it with both hands. Grey-white short permed hair,
wearing a colorful knit cardigan.
Morning sunlight from window creates soft warm lighting.
Her expression is focused as she watches something on the phone.

【Middle Action】
The grandmother's face gradually breaks into a smile as she watches
the content on her phone. Her eyes crinkle with joy.
She then starts laughing, her shoulders shaking slightly with laughter.
The movement is natural and heartwarming.

【End Frame】
The grandmother is now laughing openly, looking at her phone
with pure joy. Her warm smile fills the frame.
A genuine, infectious expression of happiness.

【Technical】
Style: realistic photography, warm family documentary style.
Camera: static medium shot, slightly low angle.
Lighting: soft morning light from window, warm tones.
Duration: 3 seconds.
Negative: anime, cartoon, illustration, sad expression, indoor artificial lighting.
```

### 镜头 1-04：林母端早餐走出

```
镜号: 1-04
时长: 4秒
景别: 全景跟随
内容: 林母从厨房端着早餐走出

【Start Frame】
A 60-year-old Chinese woman (Wang Xiulan, the mother) walking from kitchen
to dining area, carrying a tray with breakfast items.
She has a round, kind face, black short permed hair, neat home clothes.
The kitchen doorway visible in background.
Morning light fills the living room.

【Middle Action】
The mother walks steadily from kitchen to dining table,
carrying the breakfast tray carefully.
She glances at the grandmother on the sofa as she passes.
Her movement is calm and practiced, showing the routine of daily life.

【End Frame】
The mother has reached the dining table, placing the tray down.
Breakfast items visible: porridge bowl, steamed buns, pickles, eggs.

【Technical】
Style: realistic photography, domestic scene.
Camera: follow shot as character walks.
Lighting: warm morning interior light.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, formal wear.
```

### 镜头 1-05~1-14：对话场景（简化）

```
镜头 1-05: 林母放下早餐 (3s, MS)
- 林母放下碗筷，对林奶奶说话

镜头 1-06: 林奶奶回应 (3s, MS)
- 林奶奶头也不抬继续看手机

镜头 1-07: 林小雨冲出房间 (3s, FS Follow)
- 林小雨睡衣外套，头发乱糟糟跑出

镜头 1-08: 林小雨焦急 (2s, CU)
- "妈！我的黑毛衣呢！"

镜头 1-09: 林母回答 (3s, MS)
- "在阳台上，昨晚洗了"

镜头 1-10: 林小雨想起 (2s, CU)
- "不是我，是哥！哥今天要相亲！"

镜头 1-11: 子恒走出房间 (4s, FS→Pan)
- 子恒穿浅蓝衬衫走出，略显紧张

镜头 1-12: 子恒无奈 (3s, CU)
- "小雨，能不能不要到处说"

镜头 1-13: 林母走向子恒 (4s, MS)
- 林母眼睛一亮，开始整理子恒

镜头 1-14: 林母整理子恒衣领 (4s, Two-shot)
- "今天可是大日子！"
```

---

## 四、场景2：相亲角·子恒翻车（0:45-2:00）

### 镜头 2-01：相亲角全景

```
镜号: 2-01
时长: 5秒
景别: 远景
内容: 公园相亲角全景，人群熙攘

【Start Frame】
Wide establishing shot of a Chinese public park matchmaking corner
on a Saturday morning, 10:00 AM. Large trees with matchmaking signs
hanging from branches. Resume papers spread on the ground.
Crowded with elderly people in groups, chatting animatedly.
Bright morning sunlight, dappled light through tree leaves.
Green trees, colorful clothing of the crowd, red matchmaking signs.

【Middle Action】
The crowd of elderly people continues their animated conversations.
Some people move slowly through the frame.
Leaves rustle gently in the breeze.
The energy is lively and bustling.
Subtle movement throughout the scene, maintaining the busy atmosphere.

【End Frame】
The wide shot continues, showing the full extent of the matchmaking corner.
The scene feels authentic and full of life,
capturing the unique atmosphere of this Chinese cultural phenomenon.

【Technical】
Style: realistic photography, documentary style, street photography.
Camera: static wide shot, establishing shot.
Lighting: bright morning sunlight, dappled shadows from trees.
Duration: 5 seconds.
Negative: anime, cartoon, illustration, empty, night, indoor.
```

### 镜头 2-03：子恒格格不入

```
镜号: 2-03
时长: 3秒
景别: 全景
内容: 子恒站在相亲角，明显不自在

【Start Frame】
A 28-year-old Chinese man (Lin Ziheng) standing in the middle of
a busy park matchmaking corner. He is wearing a light blue button-up shirt
and dark grey trousers. Surrounded by elderly people chatting and
matchmaking signs everywhere. He looks clearly out of place,
standing stiffly with his head down looking at his phone.
Bright morning sunlight, green park background with colorful crowd.

【Middle Action】
Ziheng shifts his weight awkwardly from one foot to another.
He glances up briefly at the chaotic scene around him,
then quickly looks back down at his phone,
pretending to be busy. His discomfort is visible in his body language.

【End Frame】
Ziheng is still looking at his phone, trying to avoid eye contact
with the bustling matchmaking scene around him.
His expression shows a mix of awkwardness and resignation.

【Technical】
Style: realistic photography, documentary style, environmental portrait.
Camera: static full shot.
Lighting: bright natural morning light, some dappled shadows.
Duration: 3 seconds.
Negative: anime, cartoon, illustration, confident, relaxed.
```

### 镜头 2-12：子恒内心独白

```
镜号: 2-12
时长: 2秒
景别: 近景
内容: 子恒面无表情，内心吐槽"这哪是相亲，这是面试"

【Start Frame】
Close-up of Lin Ziheng, a 28-year-old Chinese man.
His face fills the frame, light blue shirt collar visible.
His expression is completely flat, deadpan, almost expressionless.
His monolid eyes stare blankly ahead.
Soft natural lighting on his face,
blurred park background behind him.

【Middle Action】
Ziheng blinks slowly. His facial muscles remain almost motionless,
conveying inner resignation and exhaustion.
A micro-expression of slight discomfort crosses his face.
His eyes shift slightly, showing internal thoughts.

【End Frame】
Ziheng's deadpan expression remains, but his eyes reveal
his internal monologue of frustration and disbelief.
The comedic timing of his expressionless face
contrasts with the voiceover.

【Technical】
Style: realistic photography, comedic close-up, deadpan expression.
Camera: static close-up, shallow depth of field.
Lighting: soft natural light, warm tones.
Duration: 2 seconds.
Negative: anime, cartoon, illustration, emotional, laughing, crying.
```

---

## 五、场景3：相亲角·小暖登场（2:00-2:45）

### 镜头 3-01：小暖和可可走来

```
镜号: 3-01
时长: 4秒
景别: 全景跟随
内容: 小暖不情愿，可可热情，两人走近

【Start Frame】
Two young Chinese women walking towards the camera in a park.
On the left is Su Xiaonuan, 26 years old, wearing a beige turtleneck
sweater and light blue high-waisted jeans. She has medium-length
black hair with soft waves. Her expression shows reluctance and slight embarrassment.

On the right is Zhou Keke, 27 years old, wearing a stylish black blazer
over a white top. Shoulder-length black hair in a chic cut.
Her expression is enthusiastic and encouraging.

Bright morning park setting, green trees background.
Camera is positioned ahead of them, capturing their approach.

【Middle Action】
The two women walk towards and past the camera.
Keke is walking confidently, occasionally gesturing animatedly
as she speaks to Xiaonuan.
Xiaonuan walks slightly slower, her body language showing hesitation.
She looks around at the matchmaking scene with a mix of
curiosity and reluctance.

【End Frame】
The two women have walked past the camera position,
now seen from behind as they continue into the matchmaking corner.
Their contrasting attitudes are visible in their walking styles.

【Technical】
Style: realistic photography, following shot, natural movement.
Camera: static as subjects walk towards and past, medium to wide.
Lighting: bright morning sunlight, natural outdoor light.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, stiff movement.
```

---

## 六、场景4：意外相遇（2:45-3:45）⭐ 高光场景

### 镜头 4-05：馒头跳上长椅

```
镜号: 4-05
时长: 3秒
景别: 全景
内容: 橘猫突然跳上长椅，惊喜登场

【Start Frame】
A wooden park bench under large trees.
Morning sunlight filtering through leaves, creating dappled shadows.
A man (Lin Ziheng) is sitting on the bench, looking dejected.
The bench and surrounding area are visible.
Suddenly, an orange tabby cat appears at the edge of the frame.

【Middle Action】
The chubby orange tabby cat (Mantou) leaps up onto the wooden bench
with surprising agility despite its plump body.
The cat lands beside Ziheng and immediately starts sniffing the air,
its tail swishing. The movement is quick and adorable.
Ziheng's head turns in surprise towards the cat.

【End Frame】
The orange cat is now sitting on the bench next to Ziheng,
looking at him with curious yellow eyes.
Its round face and fluffy body create an immediately endearing image.
The cat seems to recognize Ziheng.

【Technical】
Style: realistic photography, cute animal moment, cinematic.
Camera: static wide shot, capturing the cat's jump.
Lighting: dappled morning sunlight through trees, warm tones.
Duration: 3 seconds.
Negative: anime, cartoon, illustration, scary cat, aggressive, thin cat.
```

### 镜头 4-11：子恒和小暖对视 ⭐⭐⭐ 核心高光

```
镜号: 4-11
时长: 4秒
景别: 双人镜头→缓慢推进
内容: 两人第一次近距离对视，心动瞬间

【Start Frame】
Two-shot medium shot of Lin Ziheng and Su Xiaonuan facing each other
in a park setting. Ziheng (28, Chinese man, light blue shirt)
has just walked up to Xiaonuan (26, Chinese woman, beige sweater,
light blue jeans). They are about an arm's length apart.
An orange tabby cat is at their feet.
Dappled sunlight through tree leaves creates a romantic atmosphere.

【Middle Action】
The two characters look into each other's eyes for the first time.
The camera slowly pushes in, closing the distance between
the audience and the characters.
Ziheng's expression shifts from awkward to subtly softened.
Xiaonuan's eyes show a spark of recognition and interest.
Time seems to slow down as they gaze at each other.
The orange cat rubs against their legs in the foreground.

【End Frame】
The camera has pushed in closer, now framing both faces
in a tighter two-shot. Their eye contact is maintained,
creating an intimate moment.
Soft, warm lighting on their faces.
This is the moment of "love at first sight" -
subtle but palpable chemistry.

【Technical】
Style: realistic photography, romantic film still, cinematic love scene.
Camera: slow push in, medium to close two-shot.
Lighting: soft dappled sunlight, golden warm tones, dreamy atmosphere.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, harsh lighting, cold tones, nervousness.
```

### 镜头 4-12：子恒视角的小暖

```
镜号: 4-12
时长: 2秒
景别: 近景
内容: 子恒视角看小暖，温柔清新

【Start Frame】
Close-up of Su Xiaonuan from Ziheng's point of view.
Her face is beautifully lit by soft dappled sunlight.
She has a gentle, warm smile. Her oval face, almond-shaped eyes
with double eyelids, and natural pink lips are visible.
Medium-length black hair frames her face.
Beige sweater visible at shoulders.
Background is softly blurred green foliage.

【Middle Action】
Xiaonuan's smile grows slightly warmer as she looks at the camera
(at Ziheng). Her eyes sparkle with kindness and a hint of interest.
A subtle, natural movement of her head tilting slightly.
The dappled light shifts slightly on her face.

【End Frame】
Xiaonuan's expression is one of genuine warmth and openness.
Her beauty is natural and approachable, not made-up or artificial.
The moment captures why Ziheng would be instantly drawn to her.

【Technical】
Style: realistic photography, POV shot, romantic close-up.
Camera: static close-up, shallow depth of field, POV perspective.
Lighting: soft dappled sunlight, warm golden tones, dreamy.
Duration: 2 seconds.
Negative: anime, cartoon, illustration, heavy makeup, artificial, cold.
```

### 镜头 4-13：小暖视角的子恒

```
镜号: 4-13
时长: 2秒
景别: 近景
内容: 小暖视角看子恒，干净阳光

【Start Frame】
Close-up of Lin Ziheng from Xiaonuan's point of view.
His face shows a mix of nervousness and sincerity.
Long rectangular face, monolid eyes with clear gaze,
short neat black hair. Light blue shirt collar visible.
Soft dappled sunlight on his face.
Background is softly blurred green foliage.

【Middle Action】
Ziheng offers a shy, genuine smile.
His eyes, previously showing nervousness,
now show a spark of hope and interest.
He swallows slightly, showing his nerves.
The dappled light plays gently across his features.

【End Frame】
Ziheng's expression settles into a sincere, hopeful look.
Despite his awkwardness, there's something genuine and trustworthy
about him that Xiaonuan (and the audience) can see.
Not conventionally handsome, but appealing in a real way.

【Technical】
Style: realistic photography, POV shot, romantic close-up.
Camera: static close-up, shallow depth of field, POV perspective.
Lighting: soft dappled sunlight, natural warm tones.
Duration: 2 seconds.
Negative: anime, cartoon, illustration, overly handsome, confident, smooth.
```

---

## 七、场景5：找猫行动（3:45-5:00）⭐ 高光场景

### 镜头 5-07：子恒蹲下学猫叫 ⭐⭐⭐ 喜剧高光

```
镜号: 5-07
时长: 4秒
景别: 近景
内容: 子恒蹲在花丛边学猫叫，笨拙又可爱

【Start Frame】
Close-up of Lin Ziheng crouching down next to a flower bush
(waist-high pink and white flowers, lush green leaves).
He is in a squatting position, knees bent, hands resting on his knees.
His expression is serious and concentrated,
as if he's about to perform an important task.
Light blue shirt slightly rumpled from crouching.
Bright morning sunlight, garden setting.

【Middle Action】
Ziheng takes a deep breath, then opens his mouth and makes
a "meow" sound. His face contorts into an earnest but
slightly ridiculous expression as he tries to imitate a cat.
He does this twice, each time with intense concentration.
The comedic contrast between his serious expression
and the silly action is the key humor.

【End Frame】
Ziheng finishes his cat call, his face still showing
earnest concentration. He looks into the flower bush,
waiting hopefully for a response.
His innocent, genuine effort makes the moment
both funny and endearing.

【Technical】
Style: realistic photography, comedic close-up, awkward charm.
Camera: static close-up, capturing facial expressions clearly.
Lighting: bright morning garden light, warm natural tones.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, confident, smooth, cool.
```

### 镜头 5-13：两人并排蹲着 ⭐⭐⭐ 温馨高光

```
镜号: 5-13
时长: 5秒
景别: 中景
内容: 两人并排蹲着，馒头在中间，阳光洒下

【Start Frame】
Medium shot of Lin Ziheng and Su Xiaonuan crouching side by side
next to a flower bush. An orange tabby cat (Mantou) sits between them.
Ziheng (light blue shirt) is on the left,
Xiaonuan (beige sweater) is on the right.
Beautiful dappled sunlight filters through tree leaves above,
creating warm golden light spots on them.
Pink and white flowers in the background.
The composition is warm and intimate.

【Middle Action】
The two characters are relaxed, no longer awkward.
They look at each other and smile softly.
The cat yawns adorably in the middle.
Sunlight shifts gently, creating moving light patterns.
Both reach out to pet the cat simultaneously,
their hands almost touching.
The moment is peaceful and intimate.

【End Frame】
The scene captures a perfect moment of connection -
two people who just met, brought together by a cat,
sharing a genuine moment of joy.
The warm lighting and natural setting
create a romantic, hopeful atmosphere.
This is the emotional heart of the episode.

【Technical】
Style: realistic photography, romantic comedy aesthetic, warm and cozy.
Camera: static medium shot, capturing both characters and cat.
Lighting: golden dappled sunlight, warm romantic tones, soft shadows.
Duration: 5 seconds.
Negative: anime, cartoon, illustration, cold lighting, tense, awkward.
```

### 镜头 5-16：子恒说"遇到你"

```
镜号: 5-16
时长: 3秒
景别: 近景
内容: 子恒认真地说"可能今天运气好，遇到了你"

【Start Frame】
Close-up of Lin Ziheng, still crouching by the flower bush.
Soft dappled light on his face.
His expression shifts from casual to more serious and sincere.
Light blue shirt visible. Green foliage background, softly blurred.

【Middle Action】
Ziheng looks directly at Xiaonuan (off-screen) and speaks earnestly.
His monolid eyes show genuine emotion as he says
"Maybe today I was lucky... to meet you."
His voice carries a hint of nervousness but also sincerity.
He realizes the double meaning of his words and pauses.

【End Frame】
Ziheng's expression shows a moment of realization -
he just said something more romantic than he intended.
A slight blush might appear. His genuine, unguarded expression
reveals his growing feelings.

【Technical】
Style: realistic photography, romantic close-up, sincere emotion.
Camera: static close-up, shallow depth of field.
Lighting: soft dappled sunlight, warm tones.
Duration: 3 seconds.
Negative: anime, cartoon, illustration, smooth, player, fake.
```

---

## 八、场景6：路边馄饨（5:00-5:45）

### 镜头 6-01：馄饨摊全景

```
镜号: 6-01
时长: 4秒
景别: 远景
内容: 馄饨摊全景，热气腾腾，烟火气

【Start Frame】
Wide establishing shot of a small Chinese street food wonton stall
in a narrow alleyway. Midday scene, around 11:30 AM.
Old but clean setup with 3-4 folding tables and plastic stools.
A large iron pot is steaming vigorously, creating white steam
rising into the air. An awning provides shade.
Old residential buildings in background.
Authentic, bustling street atmosphere.

【Middle Action】
Steam continues to rise from the large pot in billowing clouds.
The vendor (50-something Chinese man) ladles wontons into bowls.
A few customers are visible eating at the tables.
The steam catches the midday light, creating atmospheric light rays.
Life and activity throughout the scene.

【End Frame】
The wonton stall continues its busy operation.
The scene conveys warmth, authenticity, and the
comforting atmosphere of everyday Chinese street food culture.
Ready for the main characters to enter.

【Technical】
Style: realistic photography, documentary style, atmospheric.
Camera: static wide establishing shot.
Lighting: midday sun filtered by awning, steam creating light rays, warm tones.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, fancy restaurant, modern, empty.
```

### 镜头 6-13：两人对视 ⭐⭐ 心动高光

```
镜号: 6-13
时长: 4秒
景别: 双人镜头
内容: 小暖和子恒在馄饨摊对视，心动瞬间

【Start Frame】
Two-shot of Su Xiaonuan and Lin Ziheng sitting at a small folding table
at the wonton stall. Xiaonuan on the left (beige sweater),
Ziheng on the right (light blue shirt).
Bowls of wontons in front of them, steam rising gently.
The orange cat (Mantou) is visible at their feet.
Warm, cozy lighting from the stall's ambient light and
filtered midday sun. Background shows the bustling food stall.

【Middle Action】
The two characters look up simultaneously and their eyes meet.
A moment of connection passes between them.
Xiaonuan's expression softens with a warm smile.
Ziheng's eyes show genuine warmth and interest.
The steam from the wontons creates a soft, romantic atmosphere.
Time seems to slow down in this intimate moment.

【End Frame】
The characters are still looking at each other with
mutual interest and growing affection.
The warmth of the setting (both literal from the food and
emotional from the moment) creates a cozy, hopeful atmosphere.
This moment solidifies their connection.

【Technical】
Style: realistic photography, romantic comedy aesthetic, warm and intimate.
Camera: static two-shot, medium close.
Lighting: warm ambient light, steam creating soft diffusion, golden tones.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, cold, tense, awkward.
```

---

## 九、场景7：结尾·心动的开始（5:45-6:00）

### 镜头 7-03：子恒鼓起勇气

```
镜号: 7-03
时长: 3秒
景别: 近景
内容: 子恒鼓起勇气说"也很开心遇到你"

【Start Frame】
Close-up of Lin Ziheng standing at the park exit.
Bright midday sunlight, slightly harsh.
His expression shows him gathering courage,
a mix of nervousness and determination.
Light blue shirt, neat appearance.
Background shows park gate, softly blurred.

【Middle Action】
Ziheng takes a small breath, then speaks with genuine sincerity.
"And... I'm really glad I met you too."
His voice is slightly nervous but earnest.
His eyes show vulnerability as he makes this small confession.
A subtle blush might appear on his cheeks.

【End Frame】
Ziheng has finished speaking, his expression shows
a mix of hope and slight embarrassment.
His genuine, heartfelt words have been delivered.
The moment is sweet and authentic.

【Technical】
Style: realistic photography, romantic close-up, sincere moment.
Camera: static close-up, capturing subtle emotions.
Lighting: bright midday sun, natural outdoor light.
Duration: 3 seconds.
Negative: anime, cartoon, illustration, confident, smooth, fake.
```

### 镜头 7-07：子恒抱着馒头微笑 ⭐⭐⭐ 结尾画面

```
镜号: 7-07
时长: 4秒
景别: 中景
内容: 子恒抱着馒头微笑目送，温馨定格

【Start Frame】
Medium shot of Lin Ziheng standing at the park exit,
holding the orange tabby cat (Mantou) in his arms.
Bright midday sunlight creates a warm, hopeful atmosphere.
Xiaonuan has just walked away in the background (visible but out of focus).
Ziheng is looking in the direction she left,
with a gentle, contented smile on his face.
The cat looks comfortable in his arms.

【Middle Action】
Ziheng's smile grows slightly warmer as he watches Xiaonuan leave.
He looks down at the cat in his arms and whispers something to it.
The cat meows softly in response.
Ziheng looks back up, his expression full of hope and quiet happiness.
A gentle breeze moves his hair slightly.

【End Frame】
Ziheng stands contentedly holding the cat,
his expression showing the quiet happiness of
someone who has just experienced the beginning of something special.
The bright, warm lighting emphasizes the hopeful tone.
Perfect ending frame for the episode.

【Technical】
Style: realistic photography, romantic comedy ending, warm and hopeful.
Camera: static medium shot, capturing character and emotion.
Lighting: bright midday sun, warm golden tones, optimistic atmosphere.
Duration: 4 seconds.
Negative: anime, cartoon, illustration, sad, cold, dark.
```

### 镜头 7-08：子恒微笑定格

```
镜号: 7-08
时长: 3秒
景别: 特写
内容: 子恒微笑的特写，画面定格，画外音金句

【Start Frame】
Close-up of Lin Ziheng's face, a gentle smile on his lips.
His monolid eyes are soft and warm, reflecting the happiness
of the day's unexpected encounter.
Bright sunlight creates a warm glow on his features.
Background is completely blurred, focusing entirely on his expression.

【Middle Action】
Ziheng's smile remains genuine and warm.
His expression is one of quiet contentment and hope.
The camera slowly zooms in slightly or the image
begins to subtly slow down (preparing for freeze frame).
Voiceover begins: "Some people, if you miss them, it's a lifetime..."

【End Frame】
The image gently freezes on Ziheng's smiling face,
capturing the moment of hopeful anticipation.
The freeze frame holds as the voiceover completes
"...if you meet them, it's also a lifetime."
A perfect, poetic ending to the first episode.

【Technical】
Style: realistic photography, freeze frame ending, cinematic.
Camera: close-up to freeze frame.
Lighting: warm golden sunlight, hopeful atmosphere.
Duration: 3 seconds (ending in freeze frame).
Negative: anime, cartoon, illustration, sad, emotional, crying.
```

---

## 十、高光时刻汇总

| 镜号 | 画面描述 | 情感类型 | 用途 |
|------|----------|----------|------|
| 4-11 | 子恒和小暖对视 | 初见心动 | 截图/海报/预告片 |
| 5-07 | 子恒蹲下学猫叫 | 笨拙可爱 | 传播/表情包/短视频 |
| 5-13 | 两人并排蹲着，馒头在中间 | 温馨治愈 | 截图/海报/主题曲MV |
| 6-13 | 两人馄饨摊对视 | 心动瞬间 | 截图/海报 |
| 7-07 | 子恒抱着馒头微笑 | 满足期待 | 结尾画面/海报 |
| 7-08 | 子恒微笑定格 | 诗意余韵 | 结尾画面 |

---

## 十一、使用指南

### 生成流程

1. **准备阶段**
   - 生成角色 Reference 图（林子恒、苏小暖、周可可等）
   - 生成场景 Reference 图（林家客厅、公园相亲角、馄饨摊等）
   - 确定角色和场景的视觉一致性

2. **镜头生成**
   - 按场景顺序生成镜头
   - 先生成首帧和尾帧图片
   - 用 Seedance 2.0 输入首尾帧 + Prompt 生成中间过渡

3. **连贯性检查**
   - 确保相邻镜头的角色位置一致
   - 检查光线和色调的延续性
   - 验证表情变化的自然性

### 注意事项

- 角色描述关键词要保持一致
- 注意时间线的光照变化（早晨8:30→中午12:00）
- 喜剧镜头要保持自然不做作
- 浪漫镜头要细腻不浮夸

---

*文档完成日期：2026-02-26*
