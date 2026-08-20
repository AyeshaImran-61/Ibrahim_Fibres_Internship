import os
import requests
from dotenv import load_dotenv

load_dotenv()


class MuseGlimmerClient:

    def __init__(self):
        self.base_url = os.getenv("MUSE_BASE_URL")
        self.model = os.getenv("MUSE_MODEL", "muse-glimmer-30b")
        self.timeout = int(os.getenv("REQUEST_TIMEOUT", "60"))

    def generate(self, prompt: str) -> str:

        if not self.base_url:
            raise RuntimeError(
                "MUSE_BASE_URL is not configured in .env"
            )

        url = f"{self.base_url.rstrip('/')}/v1/chat/completions"

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2
        }

        response = requests.post(
            url,
            json=payload,
            timeout=self.timeout
        )

        response.raise_for_status()

        data = response.json()

        return data["choices"][0]["message"]["content"]