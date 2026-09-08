#!/usr/bin/env python3
"""
유정현 에디토리얼 매거진 Keynote (PPTX) 자동 생성 스크립트

- 16:9 와이드스크린 (1920x1080)
- 2-Column 매거진 레이아웃: 좌측(40%) 타이틀/인용구, 우측(60%) 본문
- 미색 배경 + 검정 표지 + 골드 포인트 컬러
- python-pptx로 자동 생성되는 Keynote 호환 .pptx 파일
"""

import os
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from PIL import Image
import textwrap

# ============ COLOR PALETTE ============
COLOR_CREAM = RGBColor(250, 248, 245)      # #FAF8F5
COLOR_BLACK = RGBColor(26, 26, 26)         # #1A1A1A
COLOR_GOLD = RGBColor(197, 160, 89)        # #C5A059
COLOR_DARK_GRAY = RGBColor(51, 51, 51)     # #333333
COLOR_LIGHT_GRAY = RGBColor(234, 234, 234) # #EAEAEA

# ============ CONSTANTS ============
SLIDE_WIDTH = Inches(19.2)
SLIDE_HEIGHT = Inches(10.8)
MARGIN = Inches(0.8)
COL1_LEFT = MARGIN
COL1_WIDTH = Inches(7.68)      # 40%
COL2_LEFT = COL1_LEFT + COL1_WIDTH
COL2_WIDTH = Inches(11.52)     # 60%

# ============ UTILITY FUNCTIONS ============
def add_background_color(slide, color):
    """슬라이드 배경색 설정"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text_box(slide, left, top, width, height, text, font_size=14, font_name='Noto Sans KR',
                 bold=False, italic=False, color=COLOR_DARK_GRAY, alignment=PP_ALIGN.LEFT):
    """텍스트 박스 추가"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.name = font_name
    p.font.bold = bold
    p.font.italic = italic
    p.font.color.rgb = color
    p.alignment = alignment
    return txBox

def resize_image(img_path, max_width=600, max_height=400):
    """이미지 리사이즈 (비율 유지)"""
    img = Image.open(img_path)
    img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
    return img

def add_image_placeholder(slide, left, top, width, height, label):
    """이미지 플레이스홀더 박스 추가"""
    shape = slide.shapes.add_shape(1, left, top, width, height)  # Rectangle
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLOR_LIGHT_GRAY
    shape.line.color.rgb = COLOR_GOLD
    shape.line.width = Pt(2)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    p = tf.paragraphs[0]
    p.text = f"{label}\n(이미지 필요)"
    p.font.size = Pt(12)
    p.font.name = 'Noto Sans KR'
    p.font.color.rgb = RGBColor(150, 150, 150)
    p.alignment = PP_ALIGN.CENTER

def create_cover_slide(prs):
    """표지 슬라이드 생성"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    add_background_color(slide, COLOR_BLACK)

    # 대형 타이틀
    add_text_box(slide, Inches(1), Inches(3.5), Inches(17.2), Inches(1.5),
                "유정현",
                font_size=96, font_name='Noto Serif KR', bold=True, color=RGBColor(255, 255, 255))

    # 태그라인
    add_text_box(slide, Inches(1), Inches(5.2), Inches(17.2), Inches(1.5),
                "좋은 문장이라는 씨앗을 심고\n좋은 이야기의 나무를 그리며",
                font_size=28, font_name='Noto Serif KR', italic=True,
                color=COLOR_GOLD, alignment=PP_ALIGN.CENTER)

    # 프로필
    add_text_box(slide, Inches(1), Inches(8.8), Inches(17.2), Inches(1.2),
                "Content Strategist | 영화 연출자 → 퍼포먼스 마케터 → 사업가\n우연한 아지트 공동 운영 | 월 순매출 150~250만원",
                font_size=14, font_name='Noto Sans KR', color=RGBColor(200, 200, 200),
                alignment=PP_ALIGN.CENTER)

def create_factsheet_slide(prs):
    """팩트시트 슬라이드"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, COLOR_CREAM)

    # 타이틀
    add_text_box(slide, MARGIN, MARGIN, Inches(17.6), Inches(0.8),
                "Factsheet",
                font_size=48, font_name='Noto Serif KR', bold=True, color=COLOR_BLACK)

    # 팩트 항목들 (간단한 텍스트 버전)
    facts = [
        ("교육", "서울예술대학교 영화과 (연출 전공)"),
        ("영화", "단편영화 3편 | 스태프 20~30명 리더십"),
        ("마케팅", "의료 유튜브 4채널 + 인스타 2개 운영"),
        ("사업", "우연한 아지트 | 주 50명 모객"),
        ("성과", "월 순매출 150~250만원"),
        ("루틴", "6년 연속 주 40~50km 러닝"),
    ]

    y_pos = Inches(1.2)
    for label, content in facts:
        add_text_box(slide, MARGIN, y_pos, Inches(2), Inches(0.4),
                    label, font_size=14, font_name='Noto Serif KR', bold=True, color=COLOR_GOLD)
        add_text_box(slide, Inches(2.5), y_pos, Inches(14.7), Inches(0.4),
                    content, font_size=12, font_name='Noto Sans KR', color=COLOR_DARK_GRAY)
        y_pos += Inches(0.6)

def create_chapter_slide(prs, chapter_num, chapter_title, chapter_text, image_path=None, image_label=""):
    """챕터 슬라이드 생성 (2-Column 레이아웃)"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, COLOR_CREAM)

    # ============ LEFT COLUMN (40%) ============
    # 챕터 타이틀
    add_text_box(slide, COL1_LEFT, MARGIN, COL1_WIDTH, Inches(1.2),
                f"챕터 {chapter_num}",
                font_size=28, font_name='Noto Serif KR', bold=True, color=COLOR_GOLD)

    # 챕터명
    add_text_box(slide, COL1_LEFT, Inches(1.3), COL1_WIDTH, Inches(1.5),
                chapter_title,
                font_size=24, font_name='Noto Serif KR', bold=True, color=COLOR_BLACK)

    # 인용구 박스 (첫 문장)
    first_sentence = chapter_text.split('\n')[0][:80]
    quote_box = slide.shapes.add_shape(1, COL1_LEFT, Inches(3.2), COL1_WIDTH, Inches(2))
    quote_box.fill.solid()
    quote_box.fill.fore_color.rgb = RGBColor(243, 236, 225)  # #F3ECE1
    quote_box.line.color.rgb = COLOR_GOLD
    quote_box.line.width = Pt(4)

    tf = quote_box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_top = Inches(0.1)
    tf.margin_bottom = Inches(0.1)
    tf.margin_left = Inches(0.15)
    tf.margin_right = Inches(0.15)

    p = tf.paragraphs[0]
    p.text = f'"{first_sentence}..."'
    p.font.size = Pt(12)
    p.font.name = 'Noto Serif KR'
    p.font.italic = True
    p.font.color.rgb = COLOR_DARK_GRAY
    p.alignment = PP_ALIGN.CENTER

    # ============ RIGHT COLUMN (60%) ============
    # 본문 텍스트
    text_height = Inches(6.5) if image_path else Inches(8.8)
    add_text_box(slide, COL2_LEFT, MARGIN, COL2_WIDTH, text_height,
                chapter_text[:600] + "...",  # 처음 600자만
                font_size=13, font_name='Noto Sans KR', color=COLOR_DARK_GRAY)

    # 이미지 또는 플레이스홀더
    if image_path and os.path.isfile(image_path):
        try:
            img_obj = resize_image(image_path, 400, 250)
            img_width = Inches(4.5)
            img_height = Inches(3)
            slide.shapes.add_picture(image_path, COL2_LEFT, Inches(7.2), width=img_width, height=img_height)
        except:
            add_image_placeholder(slide, COL2_LEFT, Inches(7.2), Inches(4.5), Inches(2.5), image_label)
    else:
        add_image_placeholder(slide, COL2_LEFT, Inches(7.2), Inches(4.5), Inches(2.5), image_label)

# ============ MAIN BUILD FUNCTION ============
def build_keynote():
    """Keynote 프레젠테이션 자동 생성"""
    print("=" * 60)
    print("유정현 에디토리얼 매거진 Keynote 빌드")
    print("=" * 60)

    # Presentation 생성
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    print("📝 표지 슬라이드 생성...")
    create_cover_slide(prs)

    print("📊 팩트시트 슬라이드 생성...")
    create_factsheet_slide(prs)

    # 자소서 챕터 데이터
    chapters = [
        (1, "프롤로그 & 지원 이유",
         "안녕하세요, 유정현입니다. 제가 귀사에 지원한 이유는 크게 두 가지입니다. 첫 번째는 제 자신의 결정 기준이고, 두 번째는 대표님의 사업 철학 때문입니다.",
         "images/fig1.png", "Fig 01: 기획"),

        (2, "영화",
         "어릴 적 가족들과 다큐멘터리를 즐겨 보곤 했습니다. 누군가의 삶을 깊이 있게 담아낸 영상에 마음이 이끌렸고, 자연스럽게 서울예술대학교 영화 연출 전공으로 입학하게 되었습니다.",
         "images/fig2.png", "Fig 02: 영화"),

        (3, "마케팅",
         "서울로 상경하여 시작한 일은 개인 병원 의사들의 유튜브 채널과 인스타그램을 기획하고 운영하는 PD 업무였습니다. 총 4개의 의사 유튜브 채널과 2개의 인스타그램을 전담했습니다.",
         "images/fig3.png", "Fig 03: 마케팅"),

        (4, "사업",
         "어떻게 들리실지 모르겠지만, 전 직장에서 일을 하며 저는 깊은 무기력을 겪었습니다. 무기력이라는 것은 내 노력으로 아무것도 바꿀 수 없다는 체념에서 온다고 생각했기에, 내 작은 결정 하나가 실질적인 영향력을 발휘하는 경험을 통해 에너지를 되찾고 싶었습니다.",
         "images/fig4.png", "Fig 04: 사업"),

        (5, "완수력 & 기초체력",
         "마지막으로 정리하자면, 솔직히 저는 똑똑한 사람은 아닙니다. 그저 묵묵히 고쳐나가는 사람이고, 가장 자신 있는 것은 '버티는 것'입니다.",
         None, "Fig 05: 러닝"),

        (6, "에필로그",
         "저는 완벽한 사람은 아닙니다. 하지만 나라는 사람의 단단한 코어를 가지고, 대표님의 비전에 깊이 공감하며, 이 판에서 최고가 되기 위해 끝까지 버텨낼 준비가 된 사람입니다.",
         None, "Fig 05: 마무리"),
    ]

    for ch_num, ch_title, ch_text, img_path, img_label in chapters:
        print(f"📖 챕터 {ch_num}: {ch_title} 생성...")
        create_chapter_slide(prs, ch_num, ch_title, ch_text, img_path, img_label)

    # PPTX 저장
    output_path = "Yoo_Junghyun_Editorial_Magazine.pptx"
    prs.save(output_path)

    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"\n✅ Keynote 생성 완료!")
    print(f"   📊 {output_path}")
    print(f"   💾 파일 크기: {size_mb:.2f} MB")
    print(f"   📱 슬라이드 수: {len(prs.slides)}")
    print("=" * 60)

if __name__ == '__main__':
    try:
        build_keynote()
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
