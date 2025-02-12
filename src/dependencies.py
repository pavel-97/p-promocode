from typing import Annotated

from fastapi import Depends, HTTPException, Request, status

from src.core.logger import logger
from src.pyds.payload import SPayload


async def get_payload(request: Request) -> SPayload:
    data = request.headers.get("payload")
    if data is None:
        logger.error("Header has no payload")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    payload = SPayload.model_validate_json(data)
    return payload


async def get_user_id(
    payload: Annotated[SPayload, Depends(get_payload)],
) -> int:
    user_id = payload.user_id
    if user_id is None:
        logger.error("Payload has no user_id")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return user_id
