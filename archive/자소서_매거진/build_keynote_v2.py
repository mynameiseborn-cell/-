#!/usr/bin/env python3
"""
유정현 에디토리얼 매거진 Keynote (PPTX) 자동 생성 v2
- 텍스트 중심, 이미지는 보조 역할
- Behance Editorial Portfolio 스타일 (화이트스페이스 극대화)
- 링커리어 한국 자소서 방식 (글이 주인공)
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from PIL import Image

# ============ COLOR PALETTE ============
COLOR_CREAM = RGBColor(250, 248, 245)      # #FAF8F5
COLOR_BLACK = RGBColor(26, 26, 26)         # #1A1A1A
COLOR_GOLD = RGBColor(197, 160, 89)        # #C5A059
COLOR_DARK_GRAY = RGBColor(51, 51, 51)     # #333333
COLOR_LIGHT_GRAY = RGBColor(234, 234, 234) # #EAEAEA

# ============ SLIDE DIMENSIONS ============
SLIDE_WIDTH = Inches(19.2)
SLIDE_HEIGHT = Inches(10.8)
MARGIN_H = Inches(1.0)
MARGIN_V = Inches(0.8)

# ============ UTILITY FUNCTIONS ============
def add_bg_color(slide, color):
    """슬라이드 배경색"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text_box(slide, left, top, width, height, text, size=13, bold=False,
                 italic=False, color=COLOR_DARK_GRAY, align=PP_ALIGN.LEFT,
                 font='Noto Sans KR', line_space=1.6):
    """텍스트 박스 추가 (줄간격 조정 가능)"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.margin_top = Inches(0.05)
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)

    for i, line in enumerate(text.split('\n')):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(size)
        p.font.name = font
        p.font.bold = bold
        p.font.italic = italic
        p.font.color.rgb = color
        p.alignment = align
        p.level = 0
        p.space_before = Pt(0)
        p.space_after = Pt(6)
        p.line_spacing = line_space

    return txBox

def add_image_small(slide, left, top, width, height, img_path, label):
    """작은 이미지 추가 (또는 플레이스홀더)"""
    if img_path and os.path.isfile(img_path):
        try:
            slide.shapes.add_picture(img_path, left, top, width=width, height=height)
            return
        except:
            pass

    # 플레이스홀더
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLOR_LIGHT_GRAY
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

def create_cover_slide(prs):
    """표지"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg_color(slide, COLOR_BLACK)

    add_text_box(slide, Inches(1), Inches(3.2), Inches(17.2), Inches(1.8),
                "유정현", size=120, bold=True, color=RGBColor(255, 255, 255),
                font='Noto Serif KR', align=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(1), Inches(5.2), Inches(17.2), Inches(1.2),
                "좋은 문장이라는 씨앗을 심고\n좋은 이야기의 나무를 그리며",
                size=24, italic=True, color=COLOR_GOLD, font='Noto Serif KR',
                align=PP_ALIGN.CENTER, line_space=1.5)

    add_text_box(slide, Inches(1), Inches(8.8), Inches(17.2), Inches(1),
                "Content Strategist | 영화 연출자 → 퍼포먼스 마케터 → 사업가",
                size=13, color=RGBColor(180, 180, 180), font='Noto Sans KR',
                align=PP_ALIGN.CENTER)

def create_factsheet_slide(prs):
    """팩트시트 (1페이지)"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg_color(slide, COLOR_CREAM)

    add_text_box(slide, MARGIN_H, MARGIN_V, Inches(17.2), Inches(0.6),
                "Factsheet", size=44, bold=True, font='Noto Serif KR',
                color=COLOR_GOLD)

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
                facts_text, size=12, color=COLOR_DARK_GRAY, font='Noto Sans KR',
                line_space=1.4)

def create_chapter_slide(prs, ch_num, ch_title, ch_text, img_path=None, img_label=""):
    """챕터 슬라이드 (텍스트 중심, 이미지 우측 작게)"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg_color(slide, COLOR_CREAM)

    # 타이틀 영역
    add_text_box(slide, MARGIN_H, MARGIN_V, Inches(3), Inches(0.4),
                f"챕터 {ch_num}", size=16, color=COLOR_GOLD, font='Noto Serif KR', bold=True)

    add_text_box(slide, MARGIN_H, Inches(0.65), Inches(12), Inches(0.8),
                ch_title, size=28, bold=True, font='Noto Serif KR', color=COLOR_BLACK)

    # 본문 텍스트 (좌측 80%)
    add_text_box(slide, MARGIN_H, Inches(1.6), Inches(14.4), Inches(8.5),
                ch_text, size=12, color=COLOR_DARK_GRAY, font='Noto Sans KR',
                align=PP_ALIGN.LEFT, line_space=1.7)

    # 이미지 (우측 상단, 작게)
    img_left = Inches(17.0)
    img_top = Inches(1.5)
    img_width = Inches(1.8)
    img_height = Inches(2.4)
    add_image_small(slide, img_left, img_top, img_width, img_height, img_path, img_label)

def build_keynote():
    """메인 빌드"""
    print("=" * 60)
    print("유정현 에디토리얼 매거진 Keynote v2 빌드")
    print("(텍스트 중심, Behance Editorial 스타일)")
    print("=" * 60)

    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    print("\n📝 표지 생성...")
    create_cover_slide(prs)

    print("📊 팩트시트 생성...")
    create_factsheet_slide(prs)

    # ============ 자소서 전체 원문 ============
    chapters = [
        (1, "프롤로그 & 지원 이유",
"""안녕하세요, 유정현입니다.

제가 귀사에 지원한 이유는 크게 두 가지입니다. 첫 번째는 제 자신의 결정 기준이고, 두 번째는 대표님의 사업 철학 때문입니다.

전 직장을 그만둔 지 어느덧 두 달이 흘러가고 있습니다. 퇴사를 하고 두 달 동안 회고하는 시간을 가졌습니다. '나는 일을 하며 무엇이 좋았고 무엇이 힘들었는지', '무엇을 잘하고 무엇을 못하는지'. 이런 질문들에 스스로 답해놓아야 제 자신, 그리고 제가 앞으로 함께 일할 사람들에게도 도움이 될 수 있겠다고 생각했습니다.

그래서 저는 이 질문의 답을 찾기 위해 과거를 회고하고, 그중 지속적으로 등장하는 가치들을 찾아보았습니다. 저는 독창성(고유성), 주체성, 나눔, 영향력, 공감, 진정성, 그리고 실용성이 기반된 미의식이라는 가치가 제 삶의 큰 결정들 속에 자리 잡은 코어임을 확인했습니다.

그렇다면 저는 무엇을 느꼈기에 대표님이 지휘하는 콘텐츠들을 팔로우하고 있었을까요. 우선 '무언가 다르다'라는 직감적 깨달음이 있었습니다. 대표님의 콘텐츠는 '길게 보고 만들고 있다'는 감각이 있었습니다. 참 반짝하는 것들이 넘쳐나는 시대지만, 그것을 보고 듣고 실제 사용할 사람들에 대한 애정이 결여된 콘텐츠들과는 달랐습니다.

또한 '이 사람이 그리고 있는, 가려고 하는 지점에 함께 갈 수 있었으면 좋겠다'는 생각이 들었습니다. 그 그림 속에는 사람들이 있고, 동료들이 있고, 감사함이 있고, 진심이 있다고 느껴졌습니다.

그리고 마지막으로 지원을 결심하게 된 가장 큰 계기는 공고문에 쓰셨던 "고객의 언어로 닿아 그들에게 무언가 울림을 줄 수 있다면 더 좋다"라는 문장이었습니다. 왜냐하면 그것은 언제나 제가 해왔고, 더 잘하고 싶고, 가장 가치 있다고 생각하는 일이기 때문입니다.""",
         "images/fig1.png", "Fig 01"),

        (2, "영화",
"""어릴 적 가족들과 다큐멘터리를 즐겨 보곤 했습니다. 누군가의 삶을 깊이 있게 담아낸 영상에 마음이 이끌렸고, 자연스럽게 서울예술대학교 영화 연출 전공으로 입학하게 되었습니다.

재학 기간 동안 3편의 단편영화 시나리오를 직접 쓰고 감독을 했습니다. 영화를 찍기 위해 기획하고 대본을 쓰는 과정에서 저는 제가 하고 싶은 두 가지를 명확히 알게 되었습니다. 첫 번째는 창작 활동을 통한 자기 회복이었고, 두 번째는 사람들에게 영감과 감동을 주고 싶다는 마음이었습니다.

하지만 영화를 만드는 현장에서 제가 배운 가장 큰 자산은 다름 아닌 '사람'이었습니다. 영화 현장은 돈으로 움직이는 판이 아니었습니다. 특히 졸업 후까지 이어진 작업에서 동기나 선후배 스태프 20~30명을 이끄는 일은 오직 무페이 품앗이로 이루어졌습니다. 진정성 있는 원고와 존중하는 태도가 없다면 아무도 다음 작품을 함께 해주지 않는다는 것을 깨달았습니다.

그리고 첫 번째 영화를 찍을 땐 알지 못했던 거대한 깨달음을 얻었습니다. 바로 '영화라는 매체가 진정한 의미를 갖기 위해서는 결국 관객에게 닿아야 한다'는 사실이었습니다. 의미라는 것은 창작자 혼자 가지고 있는 것도 아니고, 관객에게만 있는 것도 아닙니다. 창작물이라는 결과물을 통해 화자와 청자가 맞닿는 바로 그 지점에서 의미가 탄생합니다.""",
         "images/fig2.png", "Fig 02"),

        (3, "마케팅",
"""서울로 상경하여 시작한 일은 개인 병원 의사들의 유튜브 채널과 인스타그램을 기획하고 운영하는 PD 업무였습니다. 총 4개의 의사 유튜브 채널과 2개의 인스타그램을 전담했습니다.

이 일의 본질은 명확했습니다. 유튜브를 통해 병원 예약률을 올리고 실제 매출을 만드는 것이었습니다. "사람들은 이 영상을 왜 볼까?" "어떻게 해야 이 영상을 끝까지 보게 만들 수 있을까?" 이런 질문들에 오로지 시청자들의 시선에서 바라보는 관점의 전환이 필수적이었습니다.

초반에는 많이 힘들었지만 선배와 대표님이 축적해 둔 원리를 흡수하며 훈련했습니다. 제미나이, 클로드, GPT, 클로드코드, 안티그래비티 같은 AI 툴들을 적극적으로 도입해 촬영과 편집을 제외한 나머지 기획과 작성 업무를 효율화했고, 혼자서 감당할 수 있는 채널의 수를 늘려가며 성과를 냈습니다.

하지만 이 과정 속에서 저는 점차 소모되어 가는 제 자신을 느꼈습니다. 유튜브에 들어가 병원 채널들을 보면 똑같은 한두 글자만 다른 썸네일, 똑같은 후킹 문구, 똑같은 제목의 영상들이 넘쳐납니다. 조회수를 위해 불안감이나 소외감을 유발하는 위협적인 카피들을 남발합니다. 저는 병원 콘텐츠가 유익한 정보를 전달하는 것을 넘어 환자를 돕고 치유하는 정서적 지점도 담겨야 한다고 생각합니다.

저는 단순히 불만을 갖는 데 그치지 않고, 직접 제작 방식을 바꿔나가는 주체적인 시도를 했습니다. 클라이언트 원장님들마다 가지고 있는 고유한 장점을 다시 파악했습니다. 효율과 모방에만 의존하는 공장형 방식에서 벗어나, 개개인이 담은 고유성을 살려 채널을 다시 기획했습니다. 자극적인 위협 대신 진정성 있는 전달에 집중했고, 주춤했던 조회수와 병원 예약률이 다시 올라가기 시작했습니다.""",
         "images/fig3.png", "Fig 03"),

        (4, "사업",
"""어떻게 들리실지 모르겠지만, 전 직장에서 일을 하며 저는 깊은 무기력을 겪었습니다. 그 감정을 해결하기 위해 선임이나 대표님께 도움을 요청하기도 했지만, 태생적으로 문제의 원인을 내 안에서 먼저 찾는 편이라 스스로 해결해야 한다는 강박이 컸습니다.

병원 유튜브라는 판 안에서 끌려다니기보다, 일에서 찾지 못하는 의미를 내가 직접 만드는 판에서 찾아 삶의 균형을 맞춰야겠다고 생각했습니다. "그렇다면 나는 지금 당장 무엇을 할 수 있을까?" 질문을 던졌을 때, 성수에 스튜디오를 오픈했지만 예약이 없어 고민하던 사진과 친구의 이야기가 떠올랐습니다.

초기 자본 없이 바로 실행할 수 있는 소셜링 모임이 생각났고, 플랫폼에 진입해 모객을 시작했습니다. 서울에 상경하기 전, 영화 시나리오를 쓰며 생계를 위해 한식당 매니저로 1년간 일했던 경험이 있었기에 사람을 응대하고 공간의 온도를 만드는 일만큼은 자신 있었습니다.

처음부터 거창한 사명감으로 시작한 사업은 아니었습니다. 무기력이라는 것은 내 노력으로 아무것도 바꿀 수 없다는 체념에서 온다고 생각했기에, 내 작은 결정 하나가 실질적인 영향력을 발휘하는 경험을 통해 에너지를 되찾고 싶었습니다.

그렇게 모임을 운영하며 다시 에너지가 차오르는 것을 느꼈습니다. 하지만 얼마 지나지 않아 친구의 스튜디오를 더 이상 쓸 수 없는 상황이 찾아왔습니다. 그만둘까 하는 생각이 스쳤지만, 제 스스로와 약속했습니다. "딱 24번은 모임을 열어보고 그만두자."

저는 성수를 떠나 목동으로 장소를 옮겼습니다. 인테리어가 이미 갖춰져 있고 방문객이 적어 공간을 빌려주는 것이 사장님에게도 이득이 되는 카페를 직접 찾아냈습니다. 하지만 목동에서는 생각만큼 모객이 되지 않았습니다.

또다시 질문이 시작되었습니다. "이 모임은 왜 존재하는가?" "이 모임이 사람들에게 주는 가치는 무엇인가?" 질문을 던지고 본질을 확립한 뒤, 그 존재 이유를 모임 상세페이지 카피와 콘텐츠로 정성껏 풀어내기 시작했습니다.

그러자 예약률이 올라가고 매출이 늘어나기 시작했습니다. 마케팅비 한 푼 쓰지 않고 오직 릴스와 상세페이지 카피만으로 매주 정원이 찼습니다. 현재 운영 6개월 차에 접어든 지금, 매주 금·토·일 3일간 약 50명의 사람들을 모객하며 월 150만~250만 원의 순매출을 안정적으로 만들어내고 있습니다.""",
         "images/fig4.png", "Fig 04"),

        (5, "완수력 & 일상의 기초체력",
"""마지막으로 정리하자면, 솔직히 저는 똑똑한 사람은 아닙니다. 그저 묵묵히 고쳐나가는 사람이고, 가장 자신 있는 것은 '버티는 것'입니다.

영화과 재학 시절, 시나리오가 끝까지 써지지 않아 원형탈모가 올 정도로 깊은 압박감을 느꼈던 적이 있습니다. 하지만 결코 중간에 도망치거나 타협하지 않았습니다. 20시간 동안 자리를 지키며 엉덩이로 버텨낸 끝에 결국 시나리오의 마침표를 찍어냈습니다. 포기하지 않고 끝까지 마침표를 찍어내는 완수력의 기억이 제 안에 있습니다.

이 집요함을 지탱해 주는 것은 제 일상의 정속 루틴입니다. 저는 6년 동안 매일 달려온 러너입니다. 매주 40~50km를 달립니다. 러닝은 남과의 속도 경쟁이 아닙니다. 내 호흡에 집중하며 나만의 정속 페이스를 지켜내는 명상적 몰입의 시간입니다.

이 루틴이 저에게 기복 없는 체력과 단단함을 만들어 주었습니다. 단기적인 조회수나 순간의 수치 변화에 조급해하며 흔들리지 않는 이유도 바로 이 일상의 기초체력 덕분입니다. 기복 없는 루틴으로 시작한 일은 반드시 마침표를 찍고, 대표님 곁에서 끝까지 함께 할 단단한 내구성이 저에게 있습니다.""",
         None, "Fig 05"),

        (6, "에필로그",
"""제가 사업을 직접 경험해 보았기에, 그리고 제 나름의 철학이 확고하다는 이야기를 드렸기에 어쩌면 대표님께서는 "이 친구, 자기 고집이 너무 세서 조직에 적응하지 못하거나 금방 나가서 제 사업을 할 사람은 아닐까?"라는 의구심을 품으실 수도 있다고 생각합니다.

하지만 그 의구심에 대해 저는 정직하고 명확하게 제 답을 드리고 싶습니다.

첫째, 저는 내 사업을 해보았기에 역설적으로 대표라는 자리가 짊어진 리스크와 외로움, 그리고 진짜 오너십이 무엇인지를 몸으로 아는 사람입니다. 저는 귀사에 단순한 '월급쟁이 직업인'으로 들어갈 생각이 없습니다. 만약 합류하게 된다면, 저는 이 조직에서 대표님 곁의 가장 뛰어난 카피라이터이자 콘텐츠 마케터로서 '일등'을 찍겠다는 목표를 가지고 들어갈 것입니다.

여기서 제가 말하는 '일등'이란 단순히 조회수나 수치화된 숫자만을 의미하지 않습니다. 물론 마케팅적 성과도 중요하지만, 저 개인적으로 생각하는 진짜 일등이란 내가 만든 콘텐츠가 사람들의 마음에 남는 정도, 그 밀도감과 깊이를 의미합니다. 어설프게 간을 보거나 거쳐가는 자리가 아니라, 시장에 진짜 밀도 있는 잔상을 남기는 대체 불가능한 존재가 되는 것. 그것이 제가 이 회사에서 스스로에게 부여한 과제이자 맹세입니다.

비록 이제 영화는 하지 않기로 결정했지만, 제가 만드는 모든 것들의 근본적인 이유는 변하지 않았습니다. 저는 언제나 제가 만드는 콘텐츠를 통해 사람들의 마음 안에 '좋은 문장'이라는 씨앗을 심고, 그들의 마음에 비가 내릴 때 잠시 쉬어갈 수 있는 '좋은 이야기의 나무'를 심는 일을 해나갈 것입니다. 이것이 제가 상업적인 카피를 쓰든, 브랜딩 영상을 기획하든 결코 놓지 않을 내 모든 창작의 뿌리입니다.

둘째, 제 철학과 가치관에 대해 말씀드렸지만, 그것은 결코 타인의 의견을 배척하거나 디렉팅을 거부하는 고집이 아닙니다. 오히려 저는 타인의 피드백과 시장의 반응을 그 누구보다 빠르게 수용하고 고쳐나가는 사람입니다.

제가 중시하는 것은 '어디로 갈 것인가'에 대한 본질과 존재 이유를 서로 명확히 대화하고 이해하는 과정입니다. "왜 이 일을 해야 하는가"라는 본질에 대해 방향이 맞춰진다면, 그 목적지에 도달하는 방식이나 표현의 형태에 있어서 저는 극도로 유연하게 피드백을 흡수합니다. 자존심을 세우며 내 글을 고집하기보다, 브랜드의 성과와 고객의 마음을 움직이는 것이 저에게는 훨씬 더 중요하기 때문입니다.

카피라이팅이란 결국 내 안의 고집을 덜어내고, 타인의 언어와 세상을 진심으로 수용할 때 완성된다는 것을 잘 알고 있습니다.

저는 완벽한 사람은 아닙니다. 하지만 나라는 사람의 단단한 코어를 가지고, 대표님의 비전에 깊이 공감하며, 이 판에서 최고가 되기 위해 끝까지 버텨낼 준비가 된 사람입니다.

활자로 다 담지 못한 저라는 사람의 진정성과 구체적인 팩트시트는 함께 첨부해 드린 포트폴리오에 담아두었습니다.

화면 너머의 글이 아닌, 진짜 얼굴을 맞대고 우리의 본질과 콘텐츠에 대해 깊은 대화를 나눌 수 있는 기회가 주어지기를 바랍니다. 긴 이야기 들어주셔서 감사합니다. 유정현이었습니다.""",
         None, "Fig 06"),
    ]

    for ch_num, ch_title, ch_text, img_path, img_label in chapters:
        print(f"📖 챕터 {ch_num}: {ch_title} 생성...")
        create_chapter_slide(prs, ch_num, ch_title, ch_text, img_path, img_label)

    output_path = "Yoo_Junghyun_Editorial_Magazine.pptx"
    prs.save(output_path)

    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"\n✅ Keynote 생성 완료 (v2)!")
    print(f"   📊 {output_path}")
    print(f"   💾 파일 크기: {size_mb:.2f} MB")
    print(f"   📱 슬라이드 수: {len(prs.slides)}")
    print("=" * 60)

if __name__ == '__main__':
    try:
        build_keynote()
        # 완료 후 자동으로 Keynote에서 열기
        import subprocess
        output_path = os.path.abspath("Yoo_Junghyun_Editorial_Magazine.pptx")
        print(f"\n🚀 Keynote에서 자동으로 열기...")
        subprocess.run(['open', '-a', 'Keynote', output_path], check=False)
    except Exception as e:
        print(f"❌ 오류: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
