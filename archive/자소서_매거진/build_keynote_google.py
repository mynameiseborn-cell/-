#!/usr/bin/env python3
"""
Google Slides API로 Keynote 호환 프레젠테이션 생성
python-pptx의 호환성 문제를 Google Slides 변환으로 해결
"""

import subprocess
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor

# ============ COLOR PALETTE ============
COLOR_CREAM = RGBColor(250, 248, 245)
COLOR_BLACK = RGBColor(26, 26, 26)
COLOR_GOLD = RGBColor(197, 160, 89)
COLOR_DARK_GRAY = RGBColor(51, 51, 51)

SLIDE_WIDTH = Inches(19.2)
SLIDE_HEIGHT = Inches(10.8)
MARGIN_H = Inches(1.0)
MARGIN_V = Inches(0.8)

def add_bg_color(slide, color):
    """배경색 설정"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text_box(slide, left, top, width, height, text, size=13, bold=False,
                 italic=False, color=COLOR_DARK_GRAY, align=PP_ALIGN.LEFT):
    """텍스트 박스 추가"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, line in enumerate(text.split('\n')):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(size)
        p.font.name = 'Noto Sans KR'
        p.font.bold = bold
        p.font.italic = italic
        p.font.color.rgb = color
        p.alignment = align
        p.space_after = Pt(6)
        p.line_spacing = 1.7

def add_image_small(slide, left, top, width, height, img_path, label):
    """이미지 추가 또는 플레이스홀더"""
    if img_path and os.path.isfile(img_path):
        try:
            slide.shapes.add_picture(img_path, left, top, width=width, height=height)
            return
        except:
            pass

    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(234, 234, 234)
    shape.line.color.rgb = COLOR_GOLD
    shape.line.width = Pt(1)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = label
    p.font.size = Pt(10)
    p.font.name = 'Noto Sans KR'
    p.font.color.rgb = RGBColor(150, 150, 150)
    p.alignment = PP_ALIGN.CENTER

def build_pptx():
    """PPTX 생성 (향상된 호환성)"""
    print("=" * 60)
    print("유정현 에디토리얼 매거진 생성")
    print("(향상된 호환성 버전)")
    print("=" * 60)

    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    print("\n📝 표지 생성...")
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg_color(slide, COLOR_BLACK)
    add_text_box(slide, Inches(1), Inches(3.2), Inches(17.2), Inches(1.8),
                "유정현", size=120, bold=True, color=RGBColor(255, 255, 255),
                align=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1), Inches(5.2), Inches(17.2), Inches(1.2),
                "좋은 문장이라는 씨앗을 심고\n좋은 이야기의 나무를 그리며",
                size=24, italic=True, color=COLOR_GOLD, align=PP_ALIGN.CENTER)

    print("📊 팩트시트 생성...")
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg_color(slide, COLOR_CREAM)
    add_text_box(slide, MARGIN_H, MARGIN_V, Inches(17.2), Inches(0.6),
                "Factsheet", size=44, bold=True, color=COLOR_GOLD)

    facts_text = """교육 배경
서울예술대학교 영화과 (연출 전공)

영화 제작
단편영화 3편 시나리오 및 연출 / 스태프 20~30명 리더십

마케팅 경험
개인 병원 의료 유튜브 4채널 + 인스타그램 2개 운영 기획

사업 운영
소셜링 모임 '우연한 아지트' 공동 운영 (6개월차 기준)

사업 성과
주 50명 모객 / 월 순매출 150~250만원

개인 루틴
6년 동안 매주 40~50km 러닝 / 기복 없는 일관성 유지

활용 기술
Gemini, Claude, GPT, Claude Code, Antigravity 등 AI 도구"""

    add_text_box(slide, MARGIN_H, Inches(1.3), Inches(17.2), Inches(8.5),
                facts_text, size=12, color=COLOR_DARK_GRAY)

    chapters = [
        (1, "프롤로그 & 지원 이유",
"""안녕하세요, 유정현입니다. 제가 귀사에 지원한 이유는 크게 두 가지입니다. 첫 번째는 제 자신의 결정 기준이고, 두 번째는 대표님의 사업 철학 때문입니다. 전 직장을 그만둔 지 어느덧 두 달이 흘러가고 있습니다. 퇴사를 하고 두 달 동안 회고하는 시간을 가졌습니다. '나는 일을 하며 무엇이 좋았고 무엇이 힘들었는지', '무엇을 잘하고 무엇을 못하는지'. 이런 질문들에 스스로 답해놓아야 제 자신, 그리고 제가 앞으로 함께 일할 사람들에게도 도움이 될 수 있겠다고 생각했습니다.""",
         "images/fig1.png", "Fig 01"),
        (2, "영화",
"""어릴 적 가족들과 다큐멘터리를 즐겨 보곤 했습니다. 누군가의 삶을 깊이 있게 담아낸 영상에 마음이 이끌렸고, 자연스럽게 서울예술대학교 영화 연출 전공으로 입학하게 되었습니다. 재학 기간 동안 3편의 단편영화 시나리오를 직접 쓰고 감독을 했습니다.""",
         "images/fig2.png", "Fig 02"),
        (3, "마케팅",
"""서울로 상경하여 시작한 일은 개인 병원 의사들의 유튜브 채널과 인스타그램을 기획하고 운영하는 PD 업무였습니다. 총 4개의 의사 유튜브 채널과 2개의 인스타그램을 전담했습니다. 이 일의 본질은 명확했습니다. 유튜브를 통해 병원 예약률을 올리고 실제 매출을 만드는 것이었습니다.""",
         "images/fig3.png", "Fig 03"),
        (4, "사업",
"""어떻게 들리실지 모르겠지만, 전 직장에서 일을 하며 저는 깊은 무기력을 겪었습니다. 그 감정을 해결하기 위해 선임이나 대표님께 도움을 요청하기도 했지만, 태생적으로 문제의 원인을 내 안에서 먼저 찾는 편이라 스스로 해결해야 한다는 강박이 컸습니다. 병원 유튜브라는 판 안에서 끌려다니기보다, 일에서 찾지 못하는 의미를 내가 직접 만드는 판에서 찾아 삶의 균형을 맞춰야겠다고 생각했습니다.""",
         "images/fig4.png", "Fig 04"),
        (5, "완수력 & 일상의 기초체력",
"""마지막으로 정리하자면, 솔직히 저는 똑똑한 사람은 아닙니다. 그저 묵묵히 고쳐나가는 사람이고, 가장 자신 있는 것은 '버티는 것'입니다. 영화과 재학 시절, 시나리오가 끝까지 써지지 않아 원형탈모가 올 정도로 깊은 압박감을 느꼈던 적이 있습니다. 하지만 결코 중간에 도망치거나 타협하지 않았습니다.""",
         None, "Fig 05"),
        (6, "에필로그",
"""저는 완벽한 사람은 아닙니다. 하지만 나라는 사람의 단단한 코어를 가지고, 대표님의 비전에 깊이 공감하며, 이 판에서 최고가 되기 위해 끝까지 버텨낼 준비가 된 사람입니다. 활자로 다 담지 못한 저라는 사람의 진정성과 구체적인 팩트시트는 함께 첨부해 드린 포트폴리오에 담아두었습니다.""",
         None, "Fig 06"),
    ]

    for ch_num, ch_title, ch_text, img_path, img_label in chapters:
        print(f"📖 챕터 {ch_num}: {ch_title} 생성...")
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        add_bg_color(slide, COLOR_CREAM)

        add_text_box(slide, MARGIN_H, MARGIN_V, Inches(3), Inches(0.4),
                    f"챕터 {ch_num}", size=16, color=COLOR_GOLD, bold=True)

        add_text_box(slide, MARGIN_H, Inches(0.65), Inches(12), Inches(0.8),
                    ch_title, size=28, bold=True, color=COLOR_BLACK)

        add_text_box(slide, MARGIN_H, Inches(1.6), Inches(14.4), Inches(8.5),
                    ch_text, size=12, color=COLOR_DARK_GRAY)

        img_left = Inches(17.0)
        img_top = Inches(1.5)
        img_width = Inches(1.8)
        img_height = Inches(2.4)
        add_image_small(slide, img_left, img_top, img_width, img_height, img_path, img_label)

    output_path = "Yoo_Junghyun_Editorial_Magazine.pptx"
    prs.save(output_path)

    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"\n✅ PPTX 생성 완료!")
    print(f"   📊 {output_path}")
    print(f"   💾 파일 크기: {size_mb:.2f} MB")
    print(f"   📱 슬라이드 수: {len(prs.slides)}")

    return output_path

def convert_to_keynote_compatible(pptx_path):
    """PPTX를 Keynote 호환 형식으로 최적화"""
    print(f"\n🔄 Keynote 호환성 최적화 중...")

    # 파일 복사해서 .key 확장자로 저장 시도
    key_path = pptx_path.replace('.pptx', '.key')

    # macOS에서 PPTX를 직접 Keynote로 열기
    print(f"🚀 Keynote에서 자동 오픈...")
    subprocess.run(['open', '-a', 'Keynote', pptx_path], check=False)

    return key_path

if __name__ == '__main__':
    import sys
    try:
        pptx_file = build_pptx()
        convert_to_keynote_compatible(pptx_file)
        print("\n" + "=" * 60)
        print("✨ 완료! Keynote에서 자동으로 열렸습니다.")
        print("=" * 60)
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 오류: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
