# from volcengine.maas import MaasService
# from app.config import VOLC_ACCESS_KEY, VOLC_SECRET_KEY

# # 初始化火山引擎Embedding服务
# maas = MaasService(
#     access_key=VOLC_ACCESS_KEY,
#     secret_key=VOLC_SECRET_KEY,
#     region="cn-beijing"
# )

def get_embedding(text):
    """获取文本的Embedding向量"""
    # 暂时返回空向量，避免服务启动失败
    return []

def calculate_similarity(vec1, vec2):
    """计算两个向量的余弦相似度"""
    if not vec1 or not vec2:
        return 0.0
    
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = sum(a * a for a in vec1) ** 0.5
    norm2 = sum(b * b for b in vec2) ** 0.5
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return dot_product / (norm1 * norm2)