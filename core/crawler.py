import threading
import queue
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from core.fetcher import fetch
from core.utils import safe_print, Color


class Crawler:
    def __init__(self, base_url, max_workers=5, max_pages=20):
        self.base_url = base_url
        self.domain = urlparse(base_url).netloc
        self.visited = set()
        self.queue = queue.Queue()
        self.queue.put(base_url)
        self.max_pages = max_pages
        self.max_workers = max_workers
        self.collected = []

    def start(self):
        threads = []
        for _ in range(self.max_workers):
            t = threading.Thread(target=self.worker)
            t.daemon = True
            t.start()
            threads.append(t)

        self.queue.join()
        return self.collected

    def worker(self):
        while True:
            try:
                url = self.queue.get(timeout=1)
            except queue.Empty:
                return

            if url in self.visited:
                self.queue.task_done()
                continue

            if len(self.collected) >= self.max_pages:
                self.queue.task_done()
                continue

            self.visited.add(url)
            resp = fetch(url)

            if resp:
                safe_print(f"[Crawl] {url} ({resp.status_code})", Color.BLUE)
                self.collected.append((url, resp))
                self.extract_links(url, resp.text)

            self.queue.task_done()

    def extract_links(self, current_url, html):
        soup = BeautifulSoup(html, "html.parser")

        for a in soup.find_all("a", href=True):
            href = a["href"]
            absolute = urljoin(current_url, href)
            parsed = urlparse(absolute)

            if parsed.netloc != self.domain:
                continue

            if absolute not in self.visited:
                self.queue.put(absolute)

