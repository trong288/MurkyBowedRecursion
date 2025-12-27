import requests
import time
from typing import Dict, List
import random
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from requests.adapters import HTTPAdapter
from urllib3.util import Retry
import os
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

MAX_THREADS = 50
TIMEOUT = 15
RETRY_ATTEMPTS = 3

class OTPSpamTool:
    def __init__(self):
        self.proxies = []
        self.use_proxy = True
        self.current_proxy_idx = 0
        self.results = {"success": 0, "failed": 0, "by_api": {}}
        self.lock = threading.Lock()
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6) AppleWebKit/605.1.15"
        ]
        self.load_proxies("proxy.txt")

    def load_proxies(self, file_path):
        if not os.path.exists(file_path): return
        try:
            with open(file_path, "r") as f:
                self.proxies = [line.strip() for line in f if line.strip()]
            print(f"Loaded {len(self.proxies)} proxies")
        except: pass

    def get_proxy(self):
        if not self.use_proxy or not self.proxies: return {}
        with self.lock:
            p = self.proxies[self.current_proxy_idx % len(self.proxies)]
            self.current_proxy_idx += 1
        proxy_url = p if "://" in p else f"http://{p}"
        return {"http": proxy_url, "https": proxy_url}

    def get_random_ua(self): return random.choice(self.user_agents)

    def update_result(self, name, success):
        with self.lock:
            self.results["success" if success else "failed"] += 1
            if name not in self.results["by_api"]: self.results["by_api"][name] = {"success": 0, "failed": 0}
            self.results["by_api"][name]["success" if success else "failed"] += 1

