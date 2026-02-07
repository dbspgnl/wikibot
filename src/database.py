import chromadb
import os

class VectorDB:
    def __init__(self, db_path="./db"):
        # 물리적 경로에 데이터 저장 (NAS 재부팅 대비)
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(name="wiki_collection")

    def add_data(self, text, vector, doc_id):
        self.collection.add(
            ids=[doc_id],
            embeddings=[vector],
            documents=[text]
        )

    def search(self, query_vector, n_results=1):
        return self.collection.query(
            query_embeddings=[query_vector],
            n_results=n_results
        )