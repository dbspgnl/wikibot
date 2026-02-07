# 1. 가벼운 파이썬 이미지 선택 (알파인보다 호환성이 좋은 slim 버전 추천)
FROM python:3.10-slim

# 2. 작업 디렉토리 설정
WORKDIR /app

# 3. 필수 도구 설치 (임베딩 라이브러리 설치 시 컴파일이 필요할 수 있음)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. 의존성 파일 복사 및 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. 소스 코드 복사
COPY src/ ./src/

# 6. 환경 변수 설정 (파이썬 경로 설정)
ENV PYTHONPATH=/app/src

# 7. 포트 노출
EXPOSE 38080

# 8. 실행 (uvicorn으로 Flask 앱 실행)
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "38080"]