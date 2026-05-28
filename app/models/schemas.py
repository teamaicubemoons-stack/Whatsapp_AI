from pydantic import BaseModel
from typing import List, Optional

class WebhookValue(BaseModel):
    messaging_product: str
    metadata: dict
    contacts: Optional[List[dict]] = None
    messages: Optional[List[dict]] = None

class WebhookChange(BaseModel):
    value: WebhookValue
    field: str

class WebhookEntry(BaseModel):
    id: str
    changes: List[WebhookChange]

class WebhookRequest(BaseModel):
    object: str
    entry: List[WebhookEntry]
