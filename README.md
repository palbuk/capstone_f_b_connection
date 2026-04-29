# Reliable-Form (캡스톤 디자인)

설문 문항의 신뢰도 측정 및 관리를 위한 서비스입니다. LLM과 Rule-based 알고리즘을 활용하여 설문 문항의 품질을 평가합니다.

## 🏗️ 프로젝트 구조
- **Frontend**: React (포트: 3000)
- **Backend**: Python FastAPI (포트: 8000)

---

## 🛠️ 백엔드(Backend) 설정 가이드

### 1. 가상환경 및 패키지 설치
```bash
# 폴더 이동
cd survey/backend

# 필요한 패키지 한꺼번에 설치
pip install -r requirements.txt
# (또는 개별 설치: fastapi, uvicorn, sqlalchemy, python-dotenv, openai)



🚀 문제 해결 기록 (Troubleshooting)
개발 과정에서 발생한 주요 오류와 해결 방법입니다.

1. CORS(Cross-Origin Resource Sharing) 문제
문제: 프론트엔드(3000)에서 백엔드(8000) API 호출 시 브라우저에서 요청 차단.

해결: main.py에 CORSMiddleware를 추가하여 프론트엔드 주소(http://localhost:3000) 허용 설정.

2. ModuleNotFoundError (패키지 누락)
서버 실행 시 발생한 패키지 누락 에러와 대응 명령어입니다.

uvicorn: pip install uvicorn

sqlalchemy: pip install sqlalchemy

dotenv: pip install python-dotenv

openai: pip install openai

3. Error loading ASGI app (경로 문제)
문제: uvicorn main:app 실행 시 main 모듈을 찾을 수 없다는 에러 발생.

해결: 터미널의 현재 위치가 main.py가 있는 survey/backend 폴더인지 확인 후 명령어 실행.

4. ValueError: OPENAI_API_KEY 미설정
문제: LLM 서비스 구동 시 API 키가 없어 서버 중단.

해결: .env 파일 생성 및 유효한 OpenAI API 키 입력 후 서버 재시작.


---

아래는 프로젝트의 **기술 스택과 해결한 이슈들을 한눈에 시각화하여 확인**할 수 있는 대시보드 도구입니다. README에 들어갈 내용을 정리하거나 팀원에게 현재 상황을 공유할 때 참고해 보세요.

```json?chameleon
{"component":"LlmGeneratedComponent","props":{"height":"800px","prompt":"Create an inte