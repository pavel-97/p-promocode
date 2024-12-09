import json

from fastapi import Depends, Request


async def get_payload(request: Request):
    data = request.headers.get("payload", "{}")
    payload = json.loads(data)
    return payload


async def get_user_id(payload=Depends(get_payload)):
    user_id = payload.get("user_id")
    return user_id
