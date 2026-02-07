# WikiBot
정보들을 수집해서 질문에 대한 대답을 해주는 봇으로 모를 땐 모른다고 대답하는 RAG형식의 어플리케이션.
정보를 입력하는 인터페이스와 질문과 답변을 받는 간단한 인터페이스를 가지고 있다.

## 예상되는 구조
wikibot/
├── venv/                 # 가상환경
├── data/                 # 원본 데이터 (txt, pdf 등 저장용 - 선택사항)
├── db/                   # ChromaDB 데이터가 실제로 저장될 폴더 (나중에 도커 볼륨 연결)
├── models/               # (선택) 로컬 임베딩 모델 캐시 저장소
├── src/                  # 실제 소스 코드
│   ├── __init__.py
│   ├── database.py       # ChromaDB 연결 및 데이터 삽입/검색 로직
│   ├── embedder.py       # 한국어 모델 로드 및 임베딩 변환 로직
│   └── main.py           # 전체 실행 및 챗봇 인터페이스 (CLI 또는 API)
├── requirements.txt      # 설치 라이브러리 목록
└── Dockerfile            # iptime NAS 배포를 위한 설정 파일

## API 사용법

### 1. 정보 추가
- **Method**: `POST`
- **URL**: `http://localhost:38080/add_document`
- **Body**:
```json
{
    "document": "저장하고 싶은 텍스트 정보입니다.",
    "doc_id": "optional_unique_id"
}
```
- **성공 응답 (201)**:
```json
{
    "status": "success",
    "message": "Document added successfully",
    "doc_id": "generated_or_provided_id"
}
```

### 2. 질문하기
- **Method**: `POST`
- **URL**: `http://localhost:38080/query`
- **Body**:
```json
{
    "query": "찾고 싶은 질문 내용입니다.",
    "n_results": 1
}
```
- **성공 응답 (200)**:
```json
{
    "status": "success",
    "results": {
        "ids": [["..."]],
        "documents": [["..."]],
        "distances": [[...]],
        "metadatas": [[...]],
        "embeddings": null,
        "uris": null,
        "data": null
    }
}
```
