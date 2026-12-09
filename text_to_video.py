"""文生视频工具：基于 Runway 官方 Python SDK。

依赖安装: pip install runwayml python-dotenv
认证方式: 在项目根目录的 .env 中设置 RUNWAYML_API_SECRET。
"""

import argparse

from dotenv import load_dotenv
from runwayml import RunwayML


def main():
    parser = argparse.ArgumentParser(description="根据文字描述生成视频")
    parser.add_argument("prompt", help="视频内容的文字描述")
    parser.add_argument(
        "--model",
        default="seedance2_5",
        help="模型标识，默认为 seedance2_5",
    )
    parser.add_argument(
        "--ratio",
        default="1280:720",
        help="输出宽高比，例如 1280:720",
    )
    parser.add_argument(
        "--duration",
        type=int,
        default=5,
        help="视频时长（秒），默认为 5",
    )
    args = parser.parse_args()

    load_dotenv()
    client = RunwayML()

    task = (
        client.text_to_video.create(
            model=args.model,
            prompt_text=args.prompt,
            ratio=args.ratio,
            duration=args.duration,
        )
        .wait_for_task_output()
    )

    print(task.output[0])


if __name__ == "__main__":
    main()
