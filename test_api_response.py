import requests

# 测试API返回的数据
response = requests.get('http://localhost:8000/api/trends?limit=5')
if response.status_code == 200:
    trends = response.json()
    print(f"API返回的数据数量: {len(trends)}")
    
    # 打印前5条数据
    for i, trend in enumerate(trends[:5]):
        print(f"\n第{i+1}条:")
        print(f"关键词: {trend.get('keyword')}")
        print(f"平台: {trend.get('platforms')}")
        print(f"source_url: {trend.get('source_url')}")
        print(f"sources: {trend.get('sources')}")
else:
    print(f"API请求失败: {response.status_code}")