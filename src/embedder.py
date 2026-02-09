import torch
from sentence_transformers import SentenceTransformer

class Embedder:
    def __init__(self, model_name='jhgan/ko-sroberta-multitask'):
        # NAS 환경을 고려해 가벼운 모델 사용
        device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.model = SentenceTransformer(model_name, device=device)

    def get_vector(self, text):
        return self.model.encode(text).tolist()