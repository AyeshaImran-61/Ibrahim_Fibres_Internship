import requests
from bs4 import BeautifulSoup


class WebsiteTool:

    BASE_URL = "https://igcpk.com/"

    def fetch_page(self, url: str = BASE_URL) -> dict:

        try:
            response = requests.get(
                url,
                timeout=15,
                headers={
                    "User-Agent": "IFL-AI-Agent/1.0"
                }
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            # Remove unnecessary elements
            for element in soup(
                ["script", "style", "noscript"]
            ):
                element.decompose()

            text = soup.get_text(
                separator=" ",
                strip=True
            )

            return {
                "success": True,
                "source": url,
                "content": text[:12000]
            }

        except Exception as e:

            return {
                "success": False,
                "source": url,
                "error": str(e)
            }