import httpx
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

class MetaService:
    def __init__(self):
        self.phone_number_id = settings.WHATSAPP_PHONE_NUMBER_ID
        self.access_token = settings.WHATSAPP_ACCESS_TOKEN
        self.base_url = f"https://graph.facebook.com/v19.0/{self.phone_number_id}"

    async def send_message(self, recipient_number: str, text: str):
        """Sends a text message via WhatsApp Cloud API."""
        url = f"{self.base_url}/messages"
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": recipient_number,
            "type": "text",
            "text": {"body": text}
        }
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        logger.info(f"📤 Meta API Request: Sending POST to WhatsApp Cloud API for recipient {recipient_number}...")
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, json=payload, headers=headers)
                response.raise_for_status()
                response_data = response.json()
                logger.info(f"✅ Meta API Request Successful: message sent to {recipient_number}! Response: {response_data}")
                return response_data
            except httpx.HTTPStatusError as e:
                logger.error(f"❌ Meta API Request Failed for {recipient_number}: {e.response.text}")
                return None
            except Exception as e:
                logger.error(f"❌ Meta API Request Unexpected Error: {e}")
                return None

meta_service = MetaService()
