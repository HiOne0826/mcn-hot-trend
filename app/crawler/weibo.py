from app.crawler.base import BaseCrawler
import urllib.parse

class WeiboCrawler(BaseCrawler):
    def fetch_trends(self):
        url = "https://weibo.com/ajax/side/hotSearch"
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Referer": "https://weibo.com/",
            "Cookie": "SUB=_2AkMUg9Rtf8NxqwJRmP8SyG7kZIt3yw_EieKkgC6OJRMxHRl-yT9jqmgutBF-Xm1XrMpGhQKxJ9l2L0xK-3S8w8uWJ0"
        }

        response = self.request_with_retry(url, headers=headers)
        if not response:
            return self.fetch_trends_backup()

        try:
            data = response.json()
            trends = []
            for item in data.get("data", {}).get("realtime", []):
                heat_value = item.get("num") or item.get("raw_hot") or 0
                keyword = item.get("note") or item.get("word")
                trends.append({
                    "keyword": keyword,
                    "heat_current": int(heat_value),
                    "platform": "微博",
                    "rank": item.get("rank"),
                    "source_url": f"https://s.weibo.com/weibo?q={urllib.parse.quote(keyword)}"
                })
            return trends
        except Exception as e:
            print(f"Weibo crawler error: {e}")
            return self.fetch_trends_backup()

    def fetch_trends_backup(self):
        url = "https://api.weibo.cn/2/guest/search/hot/top"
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
                heat_value = item.get("hot") or item.get("num") or 0
                keyword = item.get("word")
                trends.append({
                    "keyword": keyword,
                    "heat_current": int(heat_value),
                    "platform": "微博",
                    "rank": item.get("rank"),
                    "source_url": f"https://s.weibo.com/weibo?q={urllib.parse.quote(keyword)}"
                })
            return trends
        except Exception as e:
            print(f"Weibo backup crawler error: {e}")
            return []

def fetch_weibo_trends():
    crawler = WeiboCrawler()
    return crawler.fetch_trends()