#!/usr/bin/env python3
"""
PPT Generator Service
PowerPoint 프레젠테이션을 생성하는 서비스입니다.
"""

import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Union
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN


class PPTGenerator:
    """PowerPoint 프레젠테이션 생성 클래스"""

    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Inches(10)
        self.prs.slide_height = Inches(7.5)

    def add_title_slide(self, title: str, subtitle: str = "") -> None:
        """타이틀 슬라이드 추가"""
        slide_layout = self.prs.slide_layouts[0]
        slide = self.prs.slides.add_slide(slide_layout)

        title_shape = slide.shapes.title
        subtitle_shape = slide.placeholders[1]

        title_shape.text = title
        if subtitle:
            subtitle_shape.text = subtitle

    def add_content_slide(self, title: str, content: Union[str, List[str]]) -> None:
        """컨텐츠 슬라이드 추가"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)

        title_shape = slide.shapes.title
        title_shape.text = title

        body_shape = slide.placeholders[1]
        text_frame = body_shape.text_frame
        text_frame.clear()

        if isinstance(content, str):
            content = [content]

        for idx, item in enumerate(content):
            if idx == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.add_paragraph()
            p.text = item
            p.level = 0

    def add_two_column_slide(self, title: str, left_content: List[str], right_content: List[str]) -> None:
        """2열 레이아웃 슬라이드 추가"""
        slide_layout = self.prs.slide_layouts[3]
        slide = self.prs.slides.add_slide(slide_layout)

        title_shape = slide.shapes.title
        title_shape.text = title

        # 왼쪽 컬럼
        left_shape = slide.placeholders[1]
        left_frame = left_shape.text_frame
        left_frame.clear()

        for idx, item in enumerate(left_content):
            if idx == 0:
                p = left_frame.paragraphs[0]
            else:
                p = left_frame.add_paragraph()
            p.text = item
            p.level = 0

        # 오른쪽 컬럼
        right_shape = slide.placeholders[2]
        right_frame = right_shape.text_frame
        right_frame.clear()

        for idx, item in enumerate(right_content):
            if idx == 0:
                p = right_frame.paragraphs[0]
            else:
                p = right_frame.add_paragraph()
            p.text = item
            p.level = 0

    def add_blank_slide(self) -> None:
        """빈 슬라이드 추가"""
        slide_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(slide_layout)
        return slide

    def save(self, filename: str) -> None:
        """프레젠테이션 저장"""
        self.prs.save(filename)
        print(f"✓ PowerPoint 파일이 생성되었습니다: {filename}")


def create_from_json(json_data: Dict) -> PPTGenerator:
    """JSON 데이터로부터 PPT 생성"""
    generator = PPTGenerator()

    # 메타데이터
    metadata = json_data.get("metadata", {})
    title = metadata.get("title", "Untitled Presentation")
    subtitle = metadata.get("subtitle", "")

    # 타이틀 슬라이드
    generator.add_title_slide(title, subtitle)

    # 슬라이드들
    slides = json_data.get("slides", [])
    for slide_data in slides:
        slide_type = slide_data.get("type", "content")
        slide_title = slide_data.get("title", "")

        if slide_type == "content":
            content = slide_data.get("content", [])
            generator.add_content_slide(slide_title, content)

        elif slide_type == "two_column":
            left = slide_data.get("left", [])
            right = slide_data.get("right", [])
            generator.add_two_column_slide(slide_title, left, right)

        elif slide_type == "blank":
            generator.add_blank_slide()

    return generator


def main():
    """메인 함수"""
    if len(sys.argv) < 2:
        print("사용법:")
        print("  python ppt_generator.py <json_file> [output_file]")
        print("  python ppt_generator.py --example")
        sys.exit(1)

    if sys.argv[1] == "--example":
        example = {
            "metadata": {
                "title": "샘플 프레젠테이션",
                "subtitle": "Python으로 생성된 PPT"
            },
            "slides": [
                {
                    "type": "content",
                    "title": "소개",
                    "content": [
                        "이것은 자동 생성된 프레젠테이션입니다",
                        "Python과 python-pptx를 사용했습니다",
                        "JSON 형식으로 쉽게 정의할 수 있습니다"
                    ]
                },
                {
                    "type": "two_column",
                    "title": "기능 소개",
                    "left": [
                        "타이틀 슬라이드",
                        "컨텐츠 슬라이드",
                        "2열 레이아웃"
                    ],
                    "right": [
                        "빈 슬라이드",
                        "자동 저장",
                        "JSON 기반"
                    ]
                },
                {
                    "type": "content",
                    "title": "감사합니다",
                    "content": ["질문이 있으신가요?"]
                }
            ]
        }

        print(json.dumps(example, indent=2, ensure_ascii=False))
        print("\n예제 JSON을 파일로 저장하려면:")
        print('  python ppt_generator.py --example > example.json')
        sys.exit(0)

    # JSON 파일 읽기
    json_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "output.pptx"

    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            json_data = json.load(f)

        generator = create_from_json(json_data)
        generator.save(output_file)

    except FileNotFoundError:
        print(f"오류: 파일을 찾을 수 없습니다: {json_file}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"오류: JSON 파싱 실패: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"오류: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
