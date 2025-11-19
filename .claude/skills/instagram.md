---
description: 인스타그램 게시물, 프로필, 해시태그 다운로더. 이미지와 비디오를 로컬로 다운로드합니다.
---

# Instagram Downloader Skill

사용자가 인스타그램 콘텐츠 다운로드를 요청하면 이 스킬을 사용합니다.

## 기능

1. **게시물 다운로드**: 특정 게시물 URL로 다운로드
2. **프로필 다운로드**: 사용자의 모든 게시물 다운로드
3. **해시태그 다운로드**: 해시태그로 검색된 게시물 다운로드

## 사용 방법

사용자의 요청을 분석하여 적절한 다운로드 모드를 선택하고 실행합니다.

### 예시

```bash
# 게시물 다운로드
python src/instagram_downloader/instagram_downloader.py post https://www.instagram.com/p/ABC123/

# 프로필 다운로드 (최대 10개)
python src/instagram_downloader/instagram_downloader.py profile username -n 10

# 해시태그 다운로드
python src/instagram_downloader/instagram_downloader.py hashtag python -n 20
```

## 주의사항

1. 인스타그램 이용약관을 준수하세요
2. 저작권이 있는 콘텐츠는 개인적 용도로만 사용하세요
3. Rate limit을 피하기 위해 적절한 간격을 두고 다운로드하세요
4. 비공개 계정은 로그인이 필요합니다

## 응답 가이드

사용자가 다운로드를 요청하면:
1. 어떤 타입의 다운로드인지 확인 (게시물/프로필/해시태그)
2. 필요한 정보 수집 (URL, 사용자명, 해시태그 등)
3. 적절한 명령어 실행
4. 다운로드 결과 확인 및 보고
