# 🚀 Claude Code 웹 솔루션

OpenAI API 관리 시스템 및 PPT Generator를 포함한 종합 웹 플랫폼입니다.

## ✨ 주요 기능

### 🤖 OpenAI API 관리 시스템
- **AI 채팅**: GPT-3.5, GPT-4 모델을 사용한 대화형 인터페이스
- **텍스트 완성**: 프롬프트 기반 텍스트 자동 생성
- **모델 관리**: 사용 가능한 OpenAI 모델 목록 조회
- **안전한 API 키 관리**: 환경 변수를 통한 보안 키 관리
- **반응형 웹 UI**: 모던하고 사용하기 쉬운 인터페이스
- **실시간 토큰 사용량 추적**: API 사용량 모니터링

### 📊 PPT Generator
- JSON 형식으로 슬라이드 구조를 정의
- 다양한 슬라이드 레이아웃 지원 (타이틀, 컨텐츠, 2열 등)
- Python 스크립트를 통한 자동 PPT 생성
- Claude와 대화하며 프레젠테이션 작성 가능

## 📦 설치 및 실행

### 1. 저장소 클론

```bash
git clone <repository-url>
cd claudecode
```

### 2. Python 가상환경 설정 (권장)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Python 의존성 설치

```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정

`.env` 파일을 생성하고 OpenAI API 키를 설정합니다:

```bash
cp .env.example .env
```

`.env` 파일을 편집하여 실제 API 키 입력:

```env
OPENAI_API_KEY=sk-proj-your-actual-api-key-here
HOST=0.0.0.0
PORT=8000
```

⚠️ **중요**:
- `.env` 파일은 절대로 Git에 커밋하지 마세요!
- API 키를 공개 메시지나 채팅에 노출하지 마세요!
- OpenAI 플랫폼에서 API 키 발급: https://platform.openai.com/api-keys

### 5. 웹 서버 실행

```bash
# 방법 1: Python으로 직접 실행
python src/api/main.py

# 방법 2: Uvicorn으로 실행 (개발 모드)
uvicorn src.api.main:app --reload
```

### 6. 브라우저에서 접속

```
http://localhost:8000
```

API 문서 확인:
```
http://localhost:8000/docs
```

## 🌐 온라인 배포

웹 애플리케이션을 온라인으로 호스팅하고 도메인을 연결하려면 [DEPLOYMENT.md](DEPLOYMENT.md) 문서를 참고하세요.

지원 플랫폼:
- ☁️ **Vercel** - 무료 서버리스 배포
- 🚂 **Railway** - 간편한 배포 및 관리
- 🎨 **Render** - 무료 티어 제공

자세한 배포 가이드는 [DEPLOYMENT.md](DEPLOYMENT.md)를 확인하세요.

---

## 📖 사용 방법

### 🤖 OpenAI API 관리 시스템

1. **AI 채팅**
   - 채팅 탭에서 AI와 대화
   - 모델 선택 (GPT-3.5, GPT-4 등)
   - Temperature, Max Tokens 조정
   - 실시간 토큰 사용량 확인

2. **텍스트 완성**
   - 텍스트 완성 탭 선택
   - 프롬프트 입력
   - AI가 텍스트를 이어서 작성

3. **모델 목록**
   - 사용 가능한 OpenAI 모델 조회
   - 새로고침으로 최신 모델 확인

### 📊 PPT Generator (Claude Skill 사용)

Claude Code에서 다음과 같이 skill을 호출할 수 있습니다:

```
/skill ppt
```

그 후 원하는 프레젠테이션 내용을 Claude에게 설명하면, Claude가 자동으로 JSON을 생성하고 PPT 파일을 만들어줍니다.

### 직접 사용

#### 1. JSON 파일 작성

`presentation.json` 파일을 생성합니다:

```json
{
  "metadata": {
    "title": "나의 프레젠테이션",
    "subtitle": "Claude로 만든 PPT"
  },
  "slides": [
    {
      "type": "content",
      "title": "소개",
      "content": [
        "첫 번째 포인트",
        "두 번째 포인트",
        "세 번째 포인트"
      ]
    },
    {
      "type": "two_column",
      "title": "비교",
      "left": ["항목 1", "항목 2"],
      "right": ["설명 1", "설명 2"]
    }
  ]
}
```

#### 2. PPT 생성

```bash
python src/ppt_service/ppt_generator.py presentation.json output.pptx
```

#### 3. 예제 보기

```bash
# 예제 JSON 구조 보기
python src/ppt_service/ppt_generator.py --example

# 예제 JSON 파일 생성
python src/ppt_service/ppt_generator.py --example > example.json

# 예제로 PPT 생성
python src/ppt_service/ppt_generator.py example.json example.pptx
```

## JSON 구조

### 메타데이터

```json
{
  "metadata": {
    "title": "프레젠테이션 제목",
    "subtitle": "부제목 (선택사항)"
  }
}
```

### 슬라이드 타입

#### Content Slide (컨텐츠 슬라이드)

```json
{
  "type": "content",
  "title": "슬라이드 제목",
  "content": [
    "불릿 포인트 1",
    "불릿 포인트 2",
    "불릿 포인트 3"
  ]
}
```

#### Two Column Slide (2열 레이아웃)

```json
{
  "type": "two_column",
  "title": "슬라이드 제목",
  "left": [
    "왼쪽 내용 1",
    "왼쪽 내용 2"
  ],
  "right": [
    "오른쪽 내용 1",
    "오른쪽 내용 2"
  ]
}
```

#### Blank Slide (빈 슬라이드)

```json
{
  "type": "blank"
}
```

## 📁 프로젝트 구조

```
claudecode/
├── .claude/
│   └── skills/
│       └── ppt.md               # Claude skill 정의
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   └── main.py              # FastAPI 백엔드 서버
│   ├── ppt_service/
│   │   ├── __init__.py
│   │   └── ppt_generator.py     # PPT 생성 로직
│   └── web/
│       ├── index.html           # 메인 웹 페이지
│       └── static/
│           ├── css/
│           │   └── style.css    # 스타일시트
│           └── js/
│               └── app.js       # 프론트엔드 로직
├── .env.example                 # 환경 변수 템플릿
├── .gitignore                   # Git 제외 파일
├── requirements.txt             # Python 의존성
├── vercel.json                  # Vercel 배포 설정
├── Procfile                     # Railway/Heroku 배포 설정
├── runtime.txt                  # Python 버전 지정
├── DEPLOYMENT.md                # 배포 가이드
└── README.md                    # 프로젝트 문서
```

## 예제

### 간단한 프레젠테이션

```json
{
  "metadata": {
    "title": "프로젝트 소개",
    "subtitle": "2024년 1분기"
  },
  "slides": [
    {
      "type": "content",
      "title": "프로젝트 개요",
      "content": [
        "목표: 고객 만족도 향상",
        "기간: 2024년 1월 - 3월",
        "팀원: 5명"
      ]
    },
    {
      "type": "two_column",
      "title": "주요 성과",
      "left": [
        "성과 1: 사용자 증가 20%",
        "성과 2: 응답시간 개선 30%"
      ],
      "right": [
        "방법: UI/UX 개선",
        "방법: 서버 최적화"
      ]
    },
    {
      "type": "content",
      "title": "다음 단계",
      "content": [
        "모바일 앱 출시",
        "AI 기능 추가",
        "글로벌 확장"
      ]
    }
  ]
}
```

## 🔐 보안 권장사항

1. ✅ `.env` 파일을 절대 Git에 커밋하지 마세요
2. ✅ API 키를 공개 메시지나 코드에 노출하지 마세요
3. ✅ OpenAI 대시보드에서 API 키 사용량 제한 설정
4. ✅ 주기적으로 API 키를 갱신하세요
5. ✅ 프로덕션 환경에서는 환경 변수 관리 서비스 사용

## 🛠️ 기술 스택

- **백엔드**: FastAPI (Python)
- **프론트엔드**: HTML5, CSS3, Vanilla JavaScript
- **AI API**: OpenAI API
- **배포**: Vercel, Railway, Render
- **기타**: Python-PPTX, Uvicorn, Pydantic

## 📚 API 엔드포인트

- `GET /` - 메인 웹 페이지
- `GET /api/health` - 서버 상태 확인
- `POST /api/chat` - AI 채팅 완료
- `POST /api/completion` - 텍스트 완성
- `GET /api/models` - 사용 가능한 모델 목록
- `GET /docs` - API 문서 (Swagger UI)

## 🐛 문제 해결

문제가 발생하면 [DEPLOYMENT.md](DEPLOYMENT.md)의 문제 해결 섹션을 참고하세요.

일반적인 문제:
- API 키 오류 → 환경 변수 확인
- CORS 오류 → CORS_ORIGINS 설정 확인
- 모듈 오류 → requirements.txt 재설치

## 📄 라이선스

MIT License

## 🤝 기여

이슈와 PR을 환영합니다!

## 📞 문의

- 프로젝트 이슈: GitHub Issues
- 배포 문제: [DEPLOYMENT.md](DEPLOYMENT.md) 참고
- OpenAI API 문제: https://platform.openai.com/docs

---

**Made with ❤️ using Claude Code**
