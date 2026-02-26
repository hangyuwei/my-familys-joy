# 《我家有喜》微电影系列

> 生育友好主题微电影策划与制作

## 项目简介

《我家有喜》是一部温馨治愈风格的微电影系列，共8集，讲述一对年轻人从恋爱、结婚到生育的完整人生旅程。

## 项目结构

```
mv/
├── docs/
│   └── plans/           # 设计文档
│       ├── 2026-02-26-wo-jia-you-xi-design.md          # 系列总设计
│       ├── 2026-02-26-wo-jia-you-xi-complete-design.md # 第一集完整设计
│       ├── 2026-02-26-veo31-prompts.md                 # Veo 3.1 Prompt
│       ├── 2026-02-26-gemini-image-prompts.md          # Gemini 图像 Prompt
│       └── 2026-02-26-episode1-storyboard-prompts.md   # 分镜脚本
├── scripts/             # 生成脚本
│   ├── config.py        # 配置文件
│   ├── generate_shot_4-11.py
│   ├── generate_shot_4-11_v2.py
│   ├── generate_character.py
│   └── download_video.py
├── output/              # 输出文件（不提交到 Git）
│   ├── videos/
│   └── characters/
└── README.md
```

## 快速开始

### 1. 安装依赖

```bash
pip install google-genai python-dotenv httpx
```

### 2. 配置 API Key

复制 `.env.example` 为 `.env` 并填入你的 API Key：

```bash
cp .env.example .env
```

编辑 `.env`:
```
GOOGLE_API_KEY=your_api_key_here
```

### 3. 运行脚本

```bash
python scripts/generate_shot_4-11.py
```

## 第一集信息

- **剧名**: 《初见·相亲翻车记》
- **时长**: 约6分钟
- **场景数**: 7个
- **镜头数**: 约52个

## 技术栈

- **视频生成**: Google Veo 3.1
- **图像生成**: Google Gemini / Imagen
- **语言**: Python 3.x

## 许可证

MIT License
