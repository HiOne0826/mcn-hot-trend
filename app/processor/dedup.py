from app.services.embedding import get_embedding, calculate_similarity
from app.config import SIMILARITY_THRESHOLD

def deduplicate_trends(trends):
    """对热点进行去重处理，合并同一热点在不同平台的信息"""
    if not trends:
        return []
    
    # 精确去重和合并
    keyword_map = {}
    for trend in trends:
        keyword = trend.get("keyword", "")
        if keyword:
            if keyword in keyword_map:
                # 合并平台信息
                existing = keyword_map[keyword]
                if trend.get("heat_current", 0) > existing.get("heat_current", 0):
                    # 保留热度更高的平台信息
                    keyword_map[keyword] = trend
            else:
                keyword_map[keyword] = trend
    
    unique_trends = list(keyword_map.values())
    
    # 语义去重和合并
    semantically_unique = []
    for trend in unique_trends:
        is_duplicate = False
        
        # 提前计算当前趋势的嵌入向量
        trend_embedding = get_embedding(trend["keyword"])
        
        # 如果嵌入向量为空，直接添加到结果中
        if not trend_embedding:
            semantically_unique.append(trend)
            continue
        
        for i, existing in enumerate(semantically_unique):
            # 计算相似度
            existing_embedding = get_embedding(existing["keyword"])
            
            # 如果嵌入向量为空，跳过
            if not existing_embedding:
                continue
                
            similarity = calculate_similarity(trend_embedding, existing_embedding)
            
            if similarity > SIMILARITY_THRESHOLD:
                # 合并平台信息
                if trend.get("heat_current", 0) > existing.get("heat_current", 0):
                    semantically_unique[i] = trend
                is_duplicate = True
                break
        
        if not is_duplicate:
            semantically_unique.append(trend)
    
    return semantically_unique