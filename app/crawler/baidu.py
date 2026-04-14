from app.crawler.base import BaseCrawler

class BaiduCrawler(BaseCrawler):
    def fetch_trends(self):
        url = "https://top.baidu.com/api/board"
        params = {
            "tab": "realtime"
        }

        response = self.request_with_retry(url, params=params)
        if not response:
            return []

        try:
            data = response.json()
            trends = []
            for item in data.get("data", {}).get("cards", [])[0].get("content", []):
                heat_value = item.get("hotScore") or item.get("heat") or 0
                trends.append({
                    "keyword": item.get("query") or item.get("word"),
                    "heat_current": int(heat_value),
                    "platform": "百度",
                    "rank": item.get("index"),
                    "source_url": item.get("url") or item.get("rawUrl") or f"https://www.baidu.com/s?wd={item.get('query')}"
                })
            return trends
        except Exception as e:
            print(f"Baidu crawler error: {e}")
            return []

def fetch_baidu_trends():
    crawler = BaiduCrawler()
    return crawler.fetch_trends()