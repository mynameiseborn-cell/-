#!/usr/bin/env python3
"""
유정현 에디토리얼 매거진 PDF 빌드 스크립트

content.html의 원고를 읽고, WeasyPrint를 사용해 A4 규격의
프로페셔널한 PDF로 렌더링합니다.

마커 주석 처리:
  <!-- FIGURE:fig1.jpg:Fig 01 -->
  → 이미지 존재 시: <figure><img src="images/fig1.jpg"></figure>
  → 이미지 미존재 시: 회색 플레이스홀더 박스 + 안내 텍스트
"""

import sys
import os
import re
from pathlib import Path

def check_dependencies():
    """WeasyPrint 설치 여부 확인"""
    try:
        import weasyprint
        return True
    except ImportError:
        print("❌ WeasyPrint가 설치되지 않았습니다.")
        print("\n설치 방법:")
        print("  1. macOS (Homebrew 필수):")
        print("     brew install pango")
        print("     pip3 install weasyprint")
        print("\n  2. 또는 프로젝트 venv 사용:")
        print("     python3 -m venv venv")
        print("     source venv/bin/activate")
        print("     pip install -r requirements.txt")
        return False

def load_html_content(content_path):
    """content.html 파일 읽기"""
    try:
        with open(content_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ 오류: {content_path} 파일을 찾을 수 없습니다.")
        print(f"   현재 디렉토리: {os.getcwd()}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 파일 읽기 오류: {e}")
        sys.exit(1)

def process_figure_markers(html_content, images_dir):
    """
    마커 주석을 처리해 이미지 요소 또는 플레이스홀더로 치환

    마커 형식: <!-- FIGURE:fig1.jpg:Fig 01 -->
    """
    pattern = r'<!-- FIGURE:([^:]+):([^:]+) -->'

    def replace_marker(match):
        filename = match.group(1)
        label = match.group(2)
        filepath = os.path.join(images_dir, filename)

        if os.path.isfile(filepath):
            # 이미지 존재 → <figure> 태그로 치환
            return f'<figure><img src="images/{filename}" alt="{label}"><figcaption>{label}</figcaption></figure>'
        else:
            # 이미지 미존재 → 플레이스홀더 박스
            return (
                f'<div class="fig-placeholder">'
                f'<div class="fig-placeholder-text">{label}</div>'
                f'<div class="fig-placeholder-text" style="font-size: 9pt; margin-top: 8pt; color: #bbb;">'
                f'이미지를 넣어주세요<br/>(예: images/{filename})</div>'
                f'</div>'
            )

    return re.sub(pattern, replace_marker, html_content)

def generate_pdf(html_content, output_path):
    """WeasyPrint로 PDF 생성"""
    try:
        from weasyprint import HTML, CSS

        print(f"🔄 PDF 생성 중...")

        # HTML 임시 파일로 저장 (WeasyPrint가 상대 경로 처리를 위해 필요)
        temp_html = '_temp_render.html'
        with open(temp_html, 'w', encoding='utf-8') as f:
            f.write(html_content)

        try:
            # HTML 렌더링
            doc = HTML(temp_html)
            doc.write_pdf(output_path)

            # 임시 파일 삭제
            os.remove(temp_html)

            # 파일 크기 계산
            size_bytes = os.path.getsize(output_path)
            size_mb = size_bytes / (1024 * 1024)

            print(f"✅ PDF 생성 완료!")
            print(f"   📄 {output_path}")
            print(f"   💾 파일 크기: {size_mb:.2f} MB")

            return True

        except Exception as e:
            if os.path.exists(temp_html):
                os.remove(temp_html)
            raise e

    except Exception as e:
        print(f"❌ PDF 렌더링 실패: {e}")
        print(f"   WeasyPrint 설치 또는 시스템 라이브러리 확인 필요")
        sys.exit(1)

def main():
    """메인 빌드 로직"""
    # 현재 디렉토리가 자소서_매거진 폴더라고 가정
    content_file = 'content.html'
    images_dir = 'images'
    output_file = 'Yoo_Junghyun_Editorial_Magazine.pdf'

    print("=" * 60)
    print("유정현 에디토리얼 매거진 PDF 빌드")
    print("=" * 60)

    # 1. 의존성 확인
    if not check_dependencies():
        sys.exit(1)

    # 2. images 디렉토리 생성 (없으면)
    os.makedirs(images_dir, exist_ok=True)

    # 3. content.html 읽기
    html_content = load_html_content(content_file)

    # 4. 마커 처리 (이미지 또는 플레이스홀더)
    html_content = process_figure_markers(html_content, images_dir)

    # 5. PDF 생성
    success = generate_pdf(html_content, output_file)

    if success:
        print("=" * 60)
        print("✨ 완성되었습니다!")
        print("=" * 60)
        return 0
    else:
        return 1

if __name__ == '__main__':
    sys.exit(main())
