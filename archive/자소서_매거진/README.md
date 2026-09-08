# 유정현 에디토리얼 매거진 PDF 빌드 시스템

원고(`content.html`)를 수정하고 한 줄의 명령어로 전문가 수준의 A4 PDF를 생성하는 자동화 파이프라인입니다.

---

## 프로젝트 구조

```
자소서_매거진/
├── content.html                           # 원고 전문 (텍스트만 수정 가능)
├── style.css                              # 디자인 시스템 (건드리지 않음)
├── build_pdf.py                           # PDF 빌드 스크립트
├── images/                                # 이미지 폴더 (fig1.jpg ~ fig5.jpg)
├── requirements.txt                       # Python 의존성
├── README.md                              # 이 파일
└── Yoo_Junghyun_Editorial_Magazine.pdf   # 생성된 PDF (빌드 후)
```

---

## 설치 (처음 한 번만)

### 1단계: Pango 시스템 라이브러리 설치 (macOS)

WeasyPrint는 PDF 렌더링을 위해 Pango/Cairo 라이브러리를 필요로 합니다.

```bash
brew install pango
```

### 2단계: Python 가상환경 & 패키지 설치

프로젝트 폴더에서:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**또는** 시스템 Python에 직접 설치 (권장하지 않음):

```bash
pip3 install -r requirements.txt
```

### 3단계: 확인

```bash
python3 -c "import weasyprint; print('✅ WeasyPrint 설치 완료')"
```

---

## 사용법

### PDF 생성 (한 줄 명령)

```bash
python3 build_pdf.py
```

**결과:**
- `Yoo_Junghyun_Editorial_Magazine.pdf` 파일 생성
- 콘솔에 성공 메시지 + 파일 크기 출력

---

## 원고 수정 & 재생성

### 텍스트 수정하기

1. `content.html`을 텍스트 에디터로 열기
2. 챕터 본문 텍스트만 수정 (HTML 태그 건드리지 않기)
3. 저장

### PDF 재생성

```bash
python3 build_pdf.py
```

수정 사항이 즉시 반영된 새 PDF 생성 ✨

---

## 이미지 추가하기

### 사진 준비

1. 편집된 포트폴리오 사진 5장 준비 (JPEG 권장)
2. `images/` 폴더에 다음 이름으로 저장:
   - `images/fig1.jpg` → 표지 직후 (프롤로그)
   - `images/fig2.jpg` → 챕터 2 (영화)
   - `images/fig3.jpg` → 챕터 3 (마케팅)
   - `images/fig4.jpg` → 챕터 4 (사업)
   - `images/fig5.jpg` → 챕터 5~6 (완수력 & 에필로그)

### PDF 재생성

```bash
python3 build_pdf.py
```

이미지가 자동으로 배치됩니다. 이전에 플레이스홀더였던 자리에 실제 사진이 들어갑니다.

---

## 디자인 상세

### 기본 규격
- **규격:** A4 (210mm × 297mm)
- **여백:** 상하좌우 20mm/18mm
- **배경:** 미색 (#FAF8F5)

### 표지 (Cover Page)
- 검정 배경 (#1A1A1A), 풀블리드
- 대형 타이틀 "유정현" (Noto Serif KR, 72pt)
- 골드 태그라인 (Noto Serif KR, 18pt 이탈릭, #C5A059)
- 하단 프로필 라인

### 팩트시트 (Factsheet)
- 원문에 명시된 핵심 수치를 표로 요약
- 헤더: 검정 배경 (#222222) 흰 글자
- 홀수/짝수 행 구분 (미색 하이라이트)

### 인용구 (Quote Box)
- 미색 배경 (#F3ECE1)
- 좌측 4px 골드 보더 (#C5A059)
- Serif 이탤릭 스타일
- 원문 흐름 중단 없이 자리에서 강조

### 페이지 브레이크
- 각 챕터는 자동으로 새 페이지에서 시작
- 인용구, 표, 이미지는 페이지 경계에서 분할되지 않음
- 제목이 페이지 하단에 고아처럼 남지 않음

---

## 문제 해결

### WeasyPrint 설치 실패

**증상:** `ModuleNotFoundError: No module named 'weasyprint'`

**해결:**
```bash
pip3 install weasyprint
```

### Pango/Cairo 라이브러리 오류

**증상:** `OSError: dyld: Library not loaded: @rpath/libpango...`

**해결:**
```bash
brew install pango
# 또는
brew install cairo
```

### PDF 렌더링 실패

**증상:** `WeasyPrint: could not paint inline boxes`

**원인:** HTML 구조 손상 (태그 실수)

**해결:**
- `content.html`의 HTML 태그 검토
- 특히 `<blockquote class="quote">` 짝 확인
- 각 `<div class="chapter">` 닫힘 확인

---

## 빌드 스크립트 상세

### 마커 주석 처리

`content.html`의 주석 마커:
```html
<!-- FIGURE:fig1.jpg:Fig 01 -->
```

**빌드 시:**
- `images/fig1.jpg` 존재 → `<figure><img src="images/fig1.jpg">` 치환
- 없음 → 회색 플레이스홀더 박스 + 안내 텍스트

### 실행 흐름
1. `content.html` 읽기
2. 마커 정규식으로 검색 및 치환
3. WeasyPrint로 HTML → PDF 렌더링
4. `Yoo_Junghyun_Editorial_Magazine.pdf` 저장

---

## 팁

- **Font Download:** Google Fonts CDN 사용 (인터넷 필수)
- **이미지 해상도:** 300dpi 이상 권장 (인쇄 품질)
- **백업:** 중요한 수정 전 `content.html` 복사본 보관
- **버전 관리:** `build_pdf.py` 실행 후 생성된 PDF는 git에 add하지 않음 (`.gitignore`에 `*.pdf` 추가)

---

## 라이선스 & 저작권

이 도구 세트는 유정현의 지원 자료 자동화를 위해 제작되었습니다.
원고의 저작권은 유정현에게 있습니다.

---

**문제 또는 기능 요청?** build_pdf.py의 스크립트 내 주석을 참고하거나 재구성 가능합니다.
