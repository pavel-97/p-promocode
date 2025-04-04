import logging
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Body, Depends, HTTPException, UploadFile, status

from src.core.logger import log_decorator, logger
from src.database import get_db
from src.exceptions import AlreadyExistsError, NotFoundError, UnvalidTableError
from src.services.loader import LoaderService

router = APIRouter(prefix="/loader", tags=["load promocodes"])


@router.post("")
@log_decorator(logging.INFO)
async def load_promocodes(
    file: UploadFile,
    laboratory_id: Annotated[int, Body(..., gt=0)],
    discount: Annotated[int, Body(..., ge=0, le=100)],
    expiration_date: Annotated[date, Body(..., description="Год-месяц-число")],
    session=Depends(get_db),
):
    """
    Router loads promocodes
    
    role: admin
    """

    try:
        await LoaderService(session=session).load(
            file=file,
            laboratory_id=laboratory_id,
            discount=discount,
            expiration_date=expiration_date,
        )
    except (NotFoundError, AlreadyExistsError, UnvalidTableError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=e.detail)
    return status.HTTP_200_OK
