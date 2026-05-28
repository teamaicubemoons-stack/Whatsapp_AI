from fastapi import APIRouter, Request, HTTPException, Query, BackgroundTasks
from app.core.config import settings
from app.services.meta_service import meta_service
from app.services.openai_service import openai_service
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

async def process_webhook_message(sender_number: str, message_text: str):
    """Processes OpenAI and WhatsApp delivery in the background."""
    logger.info(f"🤖 Calling OpenAI Service to process message in background...")
    ai_data = await openai_service.get_intent_and_response(message_text)
    logger.info(f"🧠 AI response generated. Intent: '{ai_data.get('intent')}', Language: '{ai_data.get('language')}'")
    
    logger.info(f"📤 Sending AI response back to {sender_number} via Meta service...")
    await meta_service.send_message(sender_number, ai_data.get("response"))
    logger.info(f"✨ Finished background processing for {sender_number}!")

@router.get("/webhook")
async def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_challenge: int = Query(None, alias="hub.challenge"),
    hub_verify_token: str = Query(None, alias="hub.verify_token")
):
    logger.info(f"🔍 Received Meta Verification Request: hub.mode={hub_mode}, hub.verify_token={hub_verify_token}")
    if hub_mode == "subscribe" and hub_verify_token == settings.WEBHOOK_VERIFY_TOKEN:
        logger.info("✅ Meta Verification Successful! Returning challenge.")
        return hub_challenge
    logger.error("❌ Meta Verification Failed: Verification token mismatch.")
    raise HTTPException(status_code=403, detail="Verification token mismatch")

@router.post("/webhook")
async def handle_webhook(request: Request, background_tasks: BackgroundTasks):
    data = await request.json()
    logger.info("📥 Incoming Webhook Payload received from Meta.")
    
    # WhatsApp webhook data structure
    if data.get("object") == "whatsapp_business_account":
        logger.info("📲 Payload is for 'whatsapp_business_account'. Processing entries...")
        for entry in data.get("entry", []):
            for change in entry.get("changes", []):
                value = change.get("value", {})
                if value.get("messages"):
                    logger.info(f"📨 Found {len(value.get('messages'))} message(s) in payload.")
                    for message in value.get("messages"):
                        sender_number = message.get("from")
                        logger.info(f"👤 Message sender: {sender_number}")
                        
                        # Whitelist check for testing
                        if settings.ALLOWED_TESTERS:
                            # Remove any inline comments and split by comma
                            clean_testers = str(settings.ALLOWED_TESTERS).split("#")[0].strip()
                            allowed_testers = [num.strip() for num in clean_testers.split(",") if num.strip()]
                            logger.info(f"🛡️ Whitelist filtering is active. Whitelisted numbers: {allowed_testers}")
                            if sender_number not in allowed_testers:
                                logger.warning(f"🚫 Ignored message from non-whitelisted tester: {sender_number}")
                                continue
                            logger.info(f"✅ Sender {sender_number} is whitelisted! Proceeding.")
                        
                        if message.get("type") == "text":
                            message_text = message["text"].get("body")
                            logger.info(f"💬 Message content (text): '{message_text}'")
                            
                            if message_text:
                                background_tasks.add_task(
                                    process_webhook_message,
                                    sender_number,
                                    message_text
                                )
                                logger.info(f"⏳ Added processing task to background for {sender_number}")
                        else:
                            logger.info(f"ℹ️ Ignored message from {sender_number} because type is '{message.get('type')}' (non-text).")
                                
    return {"status": "ok"}

