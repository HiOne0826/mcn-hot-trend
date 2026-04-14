from app.services.embedding import get_embedding, calculate_similarity

# 测试嵌入向量生成
print("测试嵌入向量生成...")

# 测试不同关键词的嵌入向量
keywords = [
    "恒大集团恒大地产及许家印案一审开庭",
    "许家印一审当庭认罪悔罪",
    "春日里的中国花经济",
    "苏林抵达北京开始访华行程",
    "恒大系列案在深圳开庭"
]

embeddings = []
for keyword in keywords:
    embedding = get_embedding(keyword)
    embeddings.append(embedding)
    print(f"关键词: {keyword}")
    print(f"嵌入向量长度: {len(embedding)}")
    print(f"嵌入向量前5个值: {embedding[:5]}")
    print()

# 测试相似度计算
print("测试相似度计算...")
for i, embedding1 in enumerate(embeddings):
    for j, embedding2 in enumerate(embeddings):
        if i < j:
            similarity = calculate_similarity(embedding1, embedding2)
            print(f"{keywords[i]} 和 {keywords[j]} 的相似度: {similarity}")

print("\n测试完成！")