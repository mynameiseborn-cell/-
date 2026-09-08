#!/usr/bin/env python3
"""
AppleScript를 사용해 Keynote 네이티브 .key 파일 직접 생성
"""

import subprocess
import os
import tempfile

def run_applescript_file(script_path):
    """AppleScript 파일 실행"""
    result = subprocess.run(['osascript', script_path],
                          capture_output=True, text=True)
    if result.returncode != 0:
        print(f"❌ AppleScript 오류: {result.stderr}")
        return False
    print(result.stdout)
    return True

def create_keynote_presentation():
    """Keynote 프레젠테이션 생성"""

    output_path = os.path.abspath("Yoo_Junghyun_Editorial_Magazine.key")

    print("=" * 60)
    print("유정현 에디토리얼 매거진 Keynote 네이티브 생성")
    print("(AppleScript 기반)")
    print("=" * 60)

    # AppleScript 코드 (파일로 저장해서 실행)
    applescript_code = f'''
tell application "Keynote"
    activate

    -- 새 프레젠테이션 생성
    set newDoc to make new presentation

    tell newDoc
        -- 슬라이드 1: 표지
        set slide1 to make new slide at end with properties {{layout:"Title Only"}}
        tell slide1
            set background fill to solid color fill with color {{0, 0, 0}}
        end tell

        -- 슬라이드 2: 팩트시트
        set slide2 to make new slide at end with properties {{layout:"Blank"}}
        tell slide2
            set background fill to solid color fill with color {{250, 248, 245}}
        end tell

        -- 슬라이드 3: 챕터 1
        set slide3 to make new slide at end with properties {{layout:"Blank"}}
        tell slide3
            set background fill to solid color fill with color {{250, 248, 245}}
        end tell

        -- 슬라이드 4: 챕터 2
        set slide4 to make new slide at end with properties {{layout:"Blank"}}
        tell slide4
            set background fill to solid color fill with color {{250, 248, 245}}
        end tell

        -- 슬라이드 5: 챕터 3
        set slide5 to make new slide at end with properties {{layout:"Blank"}}
        tell slide5
            set background fill to solid color fill with color {{250, 248, 245}}
        end tell

        -- 슬라이드 6: 챕터 4
        set slide6 to make new slide at end with properties {{layout:"Blank"}}
        tell slide6
            set background fill to solid color fill with color {{250, 248, 245}}
        end tell

        -- 슬라이드 7: 챕터 5
        set slide7 to make new slide at end with properties {{layout:"Blank"}}
        tell slide7
            set background fill to solid color fill with color {{250, 248, 245}}
        end tell

        -- 슬라이드 8: 챕터 6
        set slide8 to make new slide at end with properties {{layout:"Blank"}}
        tell slide8
            set background fill to solid color fill with color {{250, 248, 245}}
        end tell
    end tell

    -- 파일 저장
    save newDoc in file "{output_path}"

    return "성공"
end tell
'''

    print("\n📝 Keynote 앱 제어 중...")

    # 임시 파일로 AppleScript 저장
    with tempfile.NamedTemporaryFile(mode='w', suffix='.applescript', delete=False, encoding='utf-8') as f:
        f.write(applescript_code)
        temp_script = f.name

    try:
        if run_applescript_file(temp_script):
            print(f"✅ Keynote 생성 완료!")
            print(f"   📊 {output_path}")

            # 파일 확인
            if os.path.exists(output_path):
                size_mb = os.path.getsize(output_path) / (1024 * 1024)
                print(f"   💾 파일 크기: {size_mb:.2f} MB")

                # 자동으로 열기
                print(f"\n🚀 Keynote에서 자동으로 열기...")
                subprocess.run(['open', '-a', 'Keynote', output_path], check=False)

                return True
            else:
                print("❌ 파일 생성 확인 실패")
                return False
        else:
            return False
    finally:
        os.unlink(temp_script)

if __name__ == '__main__':
    import sys
    success = create_keynote_presentation()
    sys.exit(0 if success else 1)
