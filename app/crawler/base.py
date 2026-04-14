import requests
from abc import ABC, abstractmethod

class BaseCrawler(ABC):
    @abstractmethod
    def fetch_trends(self):
        """抓取热点数据"""
        pass
    
    def request_with_retry(self, url, headers=None, params=None, max_retries=2, timeout=10):
        """带重试的请求方法"""
        for i in range(max_retries + 1):
            try:
                response = requests.get(url, headers=headers, params=params, timeout=timeout)
                response.raise_for_status()
                return response
            except Exception as e:
                if i == max_retries:
                    print(f"Request failed after {max_retries} retries: {e}")
                    return None
                print(f"Request failed, retrying... ({i+1}/{max_retries})")