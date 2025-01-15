import json
from typing import Annotated

from fastapi import Depends, HTTPException, Request, status

from src.core.logger import logger


async def get_payload(request: Request) -> dict[str, int]:
    data = request.headers.get("payload", "{}")
    if data is None:
        logger.error("Header has no payload")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    payload = json.loads(data)
    return payload


async def get_user_id(payload: Annotated[dict, Depends(get_payload)]) -> int:
    user_id = payload.get("user_id")
    if user_id is None:
        logger.error("Payload has no user_id")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return user_id
