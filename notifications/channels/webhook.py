import requests
import hmac
import hashlib
import json

def send_webhook(subscription, payload):
    signature = hmac.new(
        subscription.secret.encode(),
        json.dumps(payload).encode(),
        hashlib.sha256,
    ).hexdigest()

    headers = {"X-Signature": signature}
    requests.post(subscription.target_url, json=payload, headers=headers, timeout=5)
