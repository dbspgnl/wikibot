import uuid
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS # CORS 임포트
from embedder import Embedder
from database import VectorDB

# Flask 앱 초기화
app = Flask(__name__)
CORS(app) # CORS 활성화

# 전역으로 Embedder와 VectorDB 인스턴스 생성
print("Loading models and initializing database...")
embedder = Embedder()
db = VectorDB()
print("Initialization complete. Server is ready.")

@app.route('/')
def index():
    return "WikiBot API server is running!"

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/add_document', methods=['POST'])
def add_document():
    # 요청 본문이 JSON인지 확인
    if not request.is_json:
        return jsonify({"status": "error", "message": "Request must be JSON"}), 400

    data = request.get_json()
    document = data.get('document')
    doc_id = data.get('doc_id')

    # 필수 필드 확인
    if not document:
        return jsonify({"status": "error", "message": "Missing 'document' field"}), 400

    # doc_id가 없으면 생성
    if not doc_id:
        doc_id = str(uuid.uuid4())

    try:
        # 텍스트를 벡터로 변환
        vector = embedder.get_vector(document)
        # DB에 데이터 추가
        db.add_data(document, vector, doc_id)
        return jsonify({"status": "success", "message": "Document added successfully", "doc_id": doc_id}), 201
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/query', methods=['POST'])
def query_document():
    # 요청 본문이 JSON인지 확인
    if not request.is_json:
        return jsonify({"status": "error", "message": "Request must be JSON"}), 400

    data = request.get_json()
    query = data.get('query')
    n_results = data.get('n_results', 1)

    # 필수 필드 확인
    if not query:
        return jsonify({"status": "error", "message": "Missing 'query' field"}), 400

    try:
        # 쿼리를 벡터로 변환
        query_vector = embedder.get_vector(query)
        # DB에서 검색
        results = db.search(query_vector, n_results=n_results)
        return jsonify({"status": "success", "results": results}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# 이 부분은 Docker에서 uvicorn으로 실행될 예정이므로, 
# 로컬 테스트용으로만 남겨두거나 삭제할 수 있습니다.
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=38080)