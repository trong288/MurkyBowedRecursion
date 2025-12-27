import requests
import time
from typing import Dict, List
import random
import string
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from requests.adapters import HTTPAdapter
from urllib3.util import Retry
import os
import sys

# Config
MAX_THREADS = 50
TIMEOUT = 15
RETRY_ATTEMPTS = 3

class OTPSpamTool:
    def __init__(self):
        self.last_names = ['Nguyễn', 'Trần', 'Lê', 'Phạm', 'Võ', 'Hoàng', 'Bùi', 'Đặng']
        self.first_names = ['Nam', 'Tuấn', 'Hương', 'Linh', 'Long', 'Duy', 'Khôi', 'Anh', 'Trang', 'Huy']

        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6) AppleWebKit/605.1.15",
            "Mozilla/5.0 (Android 11; Mobile) AppleWebKit/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:90.0) Gecko/20100101 Firefox/90.0",
        ]

        self.proxies = []
        self.use_proxy = True
        self.current_proxy_idx = 0
        self.results = {"success": 0, "failed": 0, "by_api": {}}
        self.lock = threading.Lock()
        
        # Load proxies by default
        self.load_proxies("proxy.txt")

    def get_proxy(self) -> Dict:
        if not self.use_proxy or not self.proxies:
            return {}

        with self.lock:
            proxy = self.proxies[self.current_proxy_idx % len(self.proxies)]
            self.current_proxy_idx += 1

        # Standardize proxy format
        if "://" in proxy:
            # Format: protocol://host:port or protocol://user:pass@host:port
            return {
                "http": proxy,
                "https": proxy
            }
        
        # If no protocol, assume HTTP
        # Check if it's user:pass@host:port or just host:port
        return {
            "http": f"http://{proxy}",
            "https": f"http://{proxy}"
        }

    def validate_phone(self, msisdn: str) -> bool:
        return msisdn.startswith("0") and len(msisdn) == 10 and msisdn.isdigit()

    def get_random_ua(self) -> str:
        return random.choice(self.user_agents)

    def generate_name(self) -> str:
        return f"{random.choice(self.last_names)} {random.choice(self.first_names)}"

    def update_result(self, api_name: str, status: bool):
        with self.lock:
            if status:
                self.results["success"] += 1
            else:
                self.results["failed"] += 1

            if api_name not in self.results["by_api"]:
                self.results["by_api"][api_name] = {"success": 0, "failed": 0}

            if status:
                self.results["by_api"][api_name]["success"] += 1
            else:
                self.results["by_api"][api_name]["failed"] += 1

    def create_session(self) -> requests.Session:
        session = requests.Session()
        retry = Retry(
            total=RETRY_ATTEMPTS,
            backoff_factor=0.3,
            status_forcelist=[429, 500, 502, 503, 504]
        )
        adapter = HTTPAdapter(max_retries=retry)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        return session

