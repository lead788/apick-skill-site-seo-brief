#!/usr/bin/env python3
"""사이트 SEO 점검 스킬 — URL 의 메타데이터와 링크 구조를 함께 읽어 제목·설명 길이와 링크 수를 점검합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
