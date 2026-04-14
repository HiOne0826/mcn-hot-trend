from app.crawler.base import BaseCrawler
from app.config import TIKHUB_API_KEY

class DouyinCrawler(BaseCrawler):
    def fetch_trends(self):
        # 使用备用的抖音热点榜API
        url = "https://www.douyin.com/aweme/v1/hot/search/list/"
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        
        response = self.request_with_retry(url, headers=headers)
        if not response:
            return []
        
        try:
            data = response.json()
            trends = []
            for item in data.get("data", {}).get("word_list", []):
                trends.append({
                    "keyword": item.get("word"),
                    "heat_current": int(item.get("hot_value", 0)),
                    "platform": "抖音",
                    "rank": item.get("position"),
                    "source_url": f"https://www.douyin.com/hot/search/{item.get('word')}"
                })
            return trends
        except Exception as e:
            print(f"Douyin crawler error: {e}")
            return []

def fetch_douyin_trends():
    crawler = DouyinCrawler()
    return crawler.fetch_trends()