# WhatsApp AI - WhatsApp Cloud API Automation

AI-powered backend for WhatsApp Business automation.

## Setup
1. `pip install -r requirements.txt`
2. Fill `.env` with Meta WhatsApp credentials and OpenAI API Key.
3. Run: `python -m app.main`
4. Use `ngrok` for webhook exposure.
   Webhook URL: `https://your-url/api/v1/webhook`
   Verify Token: `whatsapp_ai_verify_token` (default)

## Meta Setup Note
Ensure you have a **WhatsApp Business Account** and a **Phone Number ID** from the Meta Developer Portal.
Add the `messages` webhook subscription in the WhatsApp product configuration.
