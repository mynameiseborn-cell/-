# macOS WeasyPrint 설치 가이드

WeasyPrint는 PDF 생성을 위해 Pango/Cairo 라이브러리를 필요로 합니다.

---

## 설치 방법

### 방법 1: Homebrew (권장)

```bash
# 1. Homebrew 설치 (미설치 시)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. Pango 설치
brew install pango

# 3. 프로젝트 폴더에서
cd "/Users/mac/Desktop/우연한_프로젝트/자소서_매거진"
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# 4. 테스트
python3 build_pdf.py
```

### 방법 2: MacPorts

```bash
# MacPorts 설치 후
sudo port install pango
pip install weasyprint
```

### 방법 3: conda/mamba

```bash
conda create -n weasyprint python=3.9
conda activate weasyprint
conda install -c conda-forge pango weasyprint
```

---

## 문제 해결

| 증상 | 해결 방법 |
|------|---------|
| `libgobject-2.0-0 not found` | `brew install pango` |
| `libpango-1.0-0 not found` | `brew install pango` |
| `libcairo.so not found` | `brew install cairo` |
| Permission denied | `sudo chown -R $USER:staff /usr/local/` |

---

## Homebrew 없이 PDF 미리보기 보기

임시로 브라우저에서 HTML 미리보기를 확인하려면:

```bash
open content.html  # 기본 브라우저에서 열기
```

이 방식은 정확한 PDF 레이아웃은 아니지만 텍스트 내용은 완전히 동일합니다.

---

## 설치 완료 확인

```bash
cd "/Users/mac/Desktop/우연한_프로젝트/자소서_매거진"
source venv/bin/activate
python3 -c "import weasyprint; print('✅ WeasyPrint 설치 완료')"
python3 build_pdf.py
```

성공하면 `Yoo_Junghyun_Editorial_Magazine.pdf` 파일이 생성됩니다.

---

## 더 이상 PDF를 생성할 때마다

```bash
cd "/Users/mac/Desktop/우연한_프로젝트/자소서_매거진"
source venv/bin/activate
python3 build_pdf.py
```
