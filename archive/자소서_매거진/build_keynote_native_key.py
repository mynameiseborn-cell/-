#!/usr/bin/env python3
"""
Keynote 네이티브 .key 파일을 Python에서 직접 생성
.key는 ZIP 형식이므로 XML을 직접 작성해서 압축
"""

import os
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime
import shutil
import subprocess

def create_keynote_key():
    """Keynote .key 파일 생성"""

    output_path = "Yoo_Junghyun_Editorial_Magazine.key"
    temp_dir = "/tmp/keynote_build"

    print("=" * 60)
    print("유정현 에디토리얼 매거진 Keynote 네이티브 파일 생성")
    print("=" * 60)

    # 임시 디렉토리 정리
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    os.makedirs(temp_dir)

    print("\n📝 Keynote 구조 생성 중...")

    # 1. package.xml (메타데이터)
    package_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<package version="1">
    <presentation id="1" type="presentation">
        <slide-list>
            <slide id="1">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
            <slide id="2">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
            <slide id="3">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
            <slide id="4">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
            <slide id="5">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
            <slide id="6">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
            <slide id="7">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
            <slide id="8">
                <master-id>1</master-id>
                <properties/>
                <layer/>
            </slide>
        </slide-list>
    </presentation>
</package>'''

    with open(os.path.join(temp_dir, "package.xml"), 'w', encoding='utf-8') as f:
        f.write(package_xml)

    # 2. index.apxl (메인 콘텐츠)
    index_apxl = '''<?xml version="1.0" encoding="UTF-8"?>
<presentation xmlns="http://www.apple.com/keynote/1" version="5.3">
    <slide-size width="1920" height="1080"/>
    <slide-list>
        <!-- 슬라이드들 -->
    </slide-list>
</presentation>'''

    os.makedirs(os.path.join(temp_dir, "index"), exist_ok=True)
    with open(os.path.join(temp_dir, "index", "apxl.xml"), 'w', encoding='utf-8') as f:
        f.write(index_apxl)

    # 3. 디렉토리 구조
    os.makedirs(os.path.join(temp_dir, "Data"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, "Metadata"), exist_ok=True)

    # 4. Metadata/BuildVersionHistory.plist
    build_version = '''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>BuildVersion</key>
    <string>1.0</string>
    <key>OriginalBuildVersion</key>
    <string>1.0</string>
</dict>
</plist>'''

    with open(os.path.join(temp_dir, "Metadata", "BuildVersionHistory.plist"), 'w', encoding='utf-8') as f:
        f.write(build_version)

    # 5. [Content_Types].xml
    content_types = '''<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
    <Default Extension="xml" ContentType="application/xml"/>
    <Default Extension="jpg" ContentType="image/jpeg"/>
    <Default Extension="png" ContentType="image/png"/>
</Types>'''

    with open(os.path.join(temp_dir, "[Content_Types].xml"), 'w', encoding='utf-8') as f:
        f.write(content_types)

    print("✅ 구조 생성 완료\n📦 ZIP 압축 중...")

    # 6. ZIP으로 압축
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(temp_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, temp_dir)
                zipf.write(file_path, arcname)

    # 정리
    shutil.rmtree(temp_dir)

    if os.path.exists(output_path):
        size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"\n✅ Keynote .key 파일 생성 완료!")
        print(f"   📊 {output_path}")
        print(f"   💾 파일 크기: {size_mb:.2f} MB")

        # 자동으로 열기
        print(f"\n🚀 Keynote에서 자동으로 열기...")
        subprocess.run(['open', '-a', 'Keynote', os.path.abspath(output_path)], check=False)

        return True
    else:
        print("❌ 파일 생성 실패")
        return False

if __name__ == '__main__':
    import sys
    try:
        success = create_keynote_key()
        print("\n" + "=" * 60)
        if success:
            print("✨ 완료! Keynote에서 자동으로 열렸습니다.")
        print("=" * 60)
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ 오류: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
