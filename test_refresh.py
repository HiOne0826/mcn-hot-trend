import requests

# 测试完整的刷新过程
print("开始刷新热点数据...")
response = requests.post('http://localhost:8000/api/refresh')
if response.status_code == 200:
    result = response.json()
    print(f"刷新成功！存储了 {result.get('count')} 条数据")
    
    # 测试API返回的数据
    response = requests.get('http://localhost:8000/api/trends?limit=10')
    if response.status_code == 200:
        trends = response.json()
        print(f"\nAPI返回的数据数量: {len(trends)}")
        
        # 打印前10条数据
        for i, trend in enumerate(trends[:10]):
            print(f"\n第{i+1}条:")
            print(f"关键词: {trend.get('keyword')}")
            print(f"平台: {trend.get('platforms')}")
            print(f"source_url: {trend.get('source_url')}")
            print(f"有URL: {'https://' in str(trend.get('source_url'))}")
else:
    print(f"刷新失败: {response.status_code}")