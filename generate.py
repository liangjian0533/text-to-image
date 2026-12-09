"""文生图工具：基于 Runway 官方 Python SDK。

依赖安装: pip install runwayml python-dotenv
认证方式: 在项目根目录的 .env 中设置 RUNWAYML_API_SECRET。
"""

import argparse

from dotenv import load_dotenv
from runwayml import RunwayML


def main():
    parser = argparse.ArgumentParser(description="根据文字描述生成图片")
    parser.add_argument("prompt", help="图片内容的文字描述")
    parser.add_argument(
        "--model",
        default="seedream5_flash",
        help="模型标识，默认为 seedream5_flash",
    )
    parser.add_argument(
        "--ratio",
        default="1024:1024",
        help="输出宽高比，例如 1024:1024",
    )
    args = parser.parse_args()

    load_dotenv()
    client = RunwayML()

    task = (
        client.text_to_image.create(
            model=args.model,
            prompt_text=args.prompt,
            ratio=args.ratio,
        )
        .wait_for_task_output()
    )

    print(task.output[0])


if __name__ == "__main__":
    main()
