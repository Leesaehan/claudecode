# 🚀 배포 가이드

OpenAI API 관리 시스템을 온라인으로 호스팅하고 도메인을 연결하는 방법을 안내합니다.

## 📋 목차

1. [로컬 실행](#로컬-실행)
2. [Vercel 배포](#vercel-배포)
3. [Railway 배포](#railway-배포)
4. [Render 배포](#render-배포)
5. [도메인 연결](#도메인-연결)
6. [환경 변수 설정](#환경-변수-설정)

---

## 🏠 로컬 실행

### 1. 저장소 클론

```bash
git clone <repository-url>
cd claudecode
```

### 2. Python 가상환경 생성 및 활성화

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. 의존성 설치

```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정

`.env` 파일을 생성하고 API 키를 설정합니다:

```bash
cp .env.example .env
```

`.env` 파일을 편집하여 실제 API 키를 입력:

```env
OPENAI_API_KEY=sk-proj-your-actual-api-key-here
HOST=0.0.0.0
PORT=8000
CORS_ORIGINS=http://localhost:8000
```

⚠️ **중요**: `.env` 파일은 절대로 Git에 커밋하지 마세요!

### 5. 서버 실행

```bash
python src/api/main.py
```

또는

```bash
uvicorn src.api.main:app --reload
```

브라우저에서 `http://localhost:8000` 접속

---

## ☁️ Vercel 배포

Vercel은 무료로 Python 앱을 호스팅할 수 있는 플랫폼입니다.

### 1. Vercel 계정 생성

- [Vercel](https://vercel.com)에 접속하여 계정 생성
- GitHub 계정으로 로그인 권장

### 2. Vercel CLI 설치 (선택사항)

```bash
npm install -g vercel
```

### 3. 프로젝트 배포

#### 방법 A: GitHub 연동 (권장)

1. GitHub에 저장소 푸시
2. Vercel 대시보드에서 "New Project" 클릭
3. GitHub 저장소 선택
4. 환경 변수 설정:
   - `OPENAI_API_KEY`: 실제 OpenAI API 키 입력
5. "Deploy" 클릭

#### 방법 B: CLI 사용

```bash
vercel login
vercel
```

환경 변수 추가:

```bash
vercel env add OPENAI_API_KEY
```

### 4. 배포 URL 확인

배포 완료 후 `https://your-project.vercel.app` 형식의 URL을 받게 됩니다.

---

## 🚂 Railway 배포

Railway는 간단하고 사용하기 쉬운 배포 플랫폼입니다.

### 1. Railway 계정 생성

- [Railway](https://railway.app)에 접속
- GitHub 계정으로 로그인

### 2. 새 프로젝트 생성

1. "New Project" 클릭
2. "Deploy from GitHub repo" 선택
3. 저장소 선택

### 3. 환경 변수 설정

프로젝트 설정 > Variables에서:

```
OPENAI_API_KEY=sk-proj-your-actual-api-key
PORT=8000
```

### 4. 배포 설정

Railway는 자동으로 `Procfile`을 감지하여 배포합니다.

### 5. 도메인 확인

Settings > Domains에서 제공된 도메인 확인 또는 커스텀 도메인 추가

---

## 🎨 Render 배포

Render는 무료 티어를 제공하는 안정적인 플랫폼입니다.

### 1. Render 계정 생성

- [Render](https://render.com)에 접속
- GitHub 계정으로 로그인

### 2. 새 Web Service 생성

1. "New +" > "Web Service" 클릭
2. GitHub 저장소 연결
3. 다음 설정 입력:

   - **Name**: openai-api-manager (원하는 이름)
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn src.api.main:app --host 0.0.0.0 --port $PORT`

### 3. 환경 변수 설정

Environment 탭에서:

```
OPENAI_API_KEY=sk-proj-your-actual-api-key
```

### 4. 배포

"Create Web Service" 클릭하면 자동 배포 시작

### 5. URL 확인

배포 완료 후 `https://your-service.onrender.com` 형식의 URL 제공

⚠️ **참고**: 무료 티어는 15분 비활성 시 자동으로 슬립 모드로 전환됩니다.

---

## 🌐 도메인 연결

### 1. 도메인 구매

다음 사이트에서 도메인 구매:

- [Namecheap](https://www.namecheap.com)
- [GoDaddy](https://www.godaddy.com)
- [Google Domains](https://domains.google)
- [가비아](https://www.gabia.com) (한국)

### 2. 도메인 연결 방법

#### Vercel

1. Vercel 프로젝트 > Settings > Domains
2. 도메인 입력 (예: `myapi.com`)
3. DNS 레코드 설정:

   ```
   Type: A
   Name: @
   Value: 76.76.21.21

   Type: CNAME
   Name: www
   Value: cname.vercel-dns.com
   ```

#### Railway

1. Project Settings > Domains
2. "Custom Domain" 클릭
3. 도메인 입력
4. DNS 레코드 추가:

   ```
   Type: CNAME
   Name: @
   Value: your-app.up.railway.app
   ```

#### Render

1. Settings > Custom Domains
2. "Add Custom Domain" 클릭
3. 도메인 입력
4. DNS 레코드 추가:

   ```
   Type: CNAME
   Name: @
   Value: your-service.onrender.com
   ```

### 3. SSL/HTTPS 인증서

모든 플랫폼에서 자동으로 무료 SSL 인증서(Let's Encrypt)를 제공합니다.

---

## 🔐 환경 변수 설정

### 중요 환경 변수

```env
# 필수
OPENAI_API_KEY=sk-proj-your-key-here

# 선택 (기본값 있음)
HOST=0.0.0.0
PORT=8000
CORS_ORIGINS=https://yourdomain.com
```

### 보안 권장사항

1. ✅ `.env` 파일은 절대 Git에 커밋하지 않기
2. ✅ `.gitignore`에 `.env` 포함 확인
3. ✅ API 키는 배포 플랫폼의 환경 변수에만 저장
4. ✅ 주기적으로 API 키 갱신
5. ✅ API 키에 사용량 제한 설정

---

## 🧪 테스트

배포 후 다음 항목을 확인하세요:

1. **서버 상태**
   - `https://your-domain.com/api/health` 접속
   - 응답: `{"status": "healthy", "api_key_status": "설정됨"}`

2. **프론트엔드**
   - 메인 페이지 접속
   - 채팅, 텍스트 완성, 모델 목록 기능 테스트

3. **API 문서**
   - `https://your-domain.com/docs` 접속
   - Swagger UI 확인

---

## 📊 모니터링

### Vercel

- Analytics > Overview에서 트래픽 확인
- Logs에서 실시간 로그 확인

### Railway

- Metrics 탭에서 CPU, 메모리 사용량 확인
- Logs 탭에서 애플리케이션 로그 확인

### Render

- Metrics에서 리소스 사용량 모니터링
- Logs 탭에서 실시간 로그 확인

---

## 🆘 문제 해결

### API 키 오류

```
오류: OpenAI API 키가 설정되지 않았습니다
```

**해결**: 배포 플랫폼의 환경 변수에 `OPENAI_API_KEY` 추가

### CORS 오류

```
Access to fetch blocked by CORS policy
```

**해결**: `.env` 파일의 `CORS_ORIGINS`에 프론트엔드 도메인 추가

### 모듈을 찾을 수 없음

```
ModuleNotFoundError: No module named 'fastapi'
```

**해결**: `requirements.txt` 확인 및 재배포

### 포트 오류

```
Port already in use
```

**해결**: 다른 포트 사용 또는 기존 프로세스 종료

---

## 💰 비용 안내

### 무료 티어 비교

| 플랫폼 | 무료 제공 | 제한사항 |
|--------|-----------|----------|
| **Vercel** | 무제한 배포 | 서버리스 실행 시간 제한 |
| **Railway** | $5/월 크레딧 | 크레딧 소진 시 중단 |
| **Render** | 750시간/월 | 15분 비활성 시 슬립 |

### OpenAI API 비용

- GPT-3.5 Turbo: ~$0.0015 / 1K 토큰
- GPT-4: ~$0.03 / 1K 토큰

**예산 관리**:
- OpenAI 대시보드에서 사용량 제한 설정
- 월별 예산 알림 설정

---

## 📚 추가 자료

- [Vercel 문서](https://vercel.com/docs)
- [Railway 문서](https://docs.railway.app)
- [Render 문서](https://render.com/docs)
- [FastAPI 문서](https://fastapi.tiangolo.com)
- [OpenAI API 문서](https://platform.openai.com/docs)

---

## ✅ 체크리스트

배포 전 확인사항:

- [ ] `.env.example` 파일 확인
- [ ] `.gitignore`에 `.env` 포함
- [ ] `requirements.txt` 최신화
- [ ] OpenAI API 키 발급 및 안전하게 저장
- [ ] 로컬에서 정상 작동 확인
- [ ] Git 저장소에 푸시
- [ ] 배포 플랫폼 선택
- [ ] 환경 변수 설정
- [ ] 배포 및 테스트
- [ ] (선택) 커스텀 도메인 연결
- [ ] (선택) 사용량 모니터링 설정

---

문제가 발생하면 이슈를 생성해주세요!
