# text-to-image

基于 Runway 官方 Python SDK 的 AI 生成工具集，包含文生图、文生视频与图生视频三个脚本。

## 包含的工具

- `generate.py`：文生图，调用 `text_to_image` 接口。
- `text_to_video.py`：文生视频，调用 `text_to_video` 接口。
- `image_to_video.py`：图生视频，调用 `image_to_video` 接口。

## 前置条件

1. 在 Runway 开发者门户创建 API Key 并充值 credits。完整步骤见 [CREDENTIALS.md](CREDENTIALS.md)。
2. 若需了解项目角色的权限边界，参见 [ROLES.md](ROLES.md)。
3. 安装依赖：

```bash
pip install runwayml python-dotenv
```

4. 在项目根目录创建 `.env` 文件，内容如下：

```
RUNWAYML_API_SECRET=你的密钥
```

请确保 `.env` 不进入版本控制。

## 用法

文生图：

```bash
python generate.py "雪地中的帝企鹅，野生动物纪实摄影"
python generate.py "一只猫" --model seedream5_flash --ratio 1376:768
```

文生视频：

```bash
python text_to_video.py "山间日出的延时摄影"
python text_to_video.py "海浪拍打礁石" --model seedance2_5 --ratio 1280:720 --duration 5
```

图生视频：

```bash
python image_to_video.py "图片URL" "云朵从画面一侧飘到另一侧"
```

第一个参数也可传入 base64 编码的 data URI，用于本地图片。

三个脚本均在任务完成后打印输出链接。

## 说明

每次生成都会消耗 credits，实际费用以 Runway 计费页面为准。可用模型标识参见 Runway 官方 Models 文档。
