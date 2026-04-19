import requests
from bs4 import BeautifulSoup


class WebEnricher:
    def fetch(self, url: str) -> str:
        try:
            r = requests.get(url, timeout=5)
            soup = BeautifulSoup(r.text, "html.parser")
            return "\n".join(p.get_text() for p in soup.find_all("p"))[:4000]
        except Exception as e:
            return str(e)
