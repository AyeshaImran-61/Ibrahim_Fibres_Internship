import os
import requests


class ChatHistory:

    def __init__(self):
        self.base_url = os.getenv("APEX_ORDS_BASE_URL")

    def save_message(
        self,
        session_id,
        sender_type,
        message_text,
        model_name=None
    ):
        """
        Save a message to Oracle APEX.

        The exact ORDS endpoint will be configured once
        the CHAT_MESSAGES REST endpoint is confirmed.
        """

        if not self.base_url:
            print("APEX_ORDS_BASE_URL not configured.")
            return {
                "success": False,
                "error": "APEX_ORDS_BASE_URL not configured"
            }

        payload = {
            "session_id": session_id,
            "sender_type": sender_type,
            "message_text": message_text,
            "model_name": model_name
        }

        try:
            response = requests.post(
                self.base_url,
                json=payload,
                timeout=15
            )

            response.raise_for_status()

            return {
                "success": True,
                "data": response.json()
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }