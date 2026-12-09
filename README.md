# text-to-image

文生图工具。基于 Runway 官方 Python SDK 调用 `text_to_image` 接口，将文字描述生成图片。

## 前置条件

1. 在 Runway 开发者门户创建 API Key，密钥仅显示一次。
2. 在账户中充值 credits。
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

```bash
python generate.py "雪地中的帝企鹅，野生动物纪实摄影"

# 指定模型与宽高比
python generate.py "一只猫" --model seedream5_flash --ratio 1376:768
```

脚本等待任务完成后，打印输出图片的链接。

## 说明

每次生成都会消耗 credits，实际费用以 Runway 计费页面为准。可用模型标识参见 Runway 官方 Models 文档。
