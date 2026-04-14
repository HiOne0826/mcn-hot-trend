from app.crawler.base import BaseCrawler
import re

class ZhihuCrawler(BaseCrawler):
    def fetch_trends(self):
        url = "https://www.zhihu.com/api/v3/feed/topstory/hot-list-web"
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        
        response = self.request_with_retry(url, headers=headers)
        if not response:
            return []
        
        try:
            data = response.json()
            trends = []
            for item in data.get("data", []):
                target = item.get("target", {})
                # 从title_area.text获取标题
                title_area = target.get("title_area", {})
                keyword = title_area.get("text")
                
                # 从metrics_area.text获取热度
                metrics_area = target.get("metrics_area", {})
                metrics_text = metrics_area.get("text", "")
                heat_match = re.search(r'\d+', metrics_text)
                heat_current = int(heat_match.group()) if heat_match else 0
                
                # 从link.url获取来源链接
                link = target.get("link", {})
                source_url = link.get("url")
                
                if keyword:
                    trends.append({
                        "keyword": keyword,
                        "heat_current": heat_current,
                        "platform": "知乎",
                        "rank": item.get("rank"),
                        "source_url": source_url
                    })
            return trends
        except Exception as e:
            print(f"Zhihu crawler error: {e}")
            return []

def fetch_zhihu_trends():
    crawler = ZhihuCrawler()
    return crawler.fetch_trends()