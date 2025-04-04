import logging
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query

from src.core.logger import log_decorator, logger
from src.database import get_db
from src.exceptions import AlreadyExistsError, DatabaseError, NotFoundError
from src.pyds.laboratory import (
    SCreateLaboratory,
    SLaboratory,
    SUpdateLaboratory,
)
from src.pyds.paginator import SPaginator, SPaginatorResponse
from src.services.laboratory import LaboratoryService

router = APIRouter(prefix="/laboratory", tags=["laboratury"])


@router.get("")
@log_decorator(logging.INFO)
async def get_laboratories(
    paginator: Annotated[SPaginator, Query()], session=Depends(get_db)
) -> SPaginatorResponse[SLaboratory]:
    """
    Router returns laboratories
    
    role: user, admin
    """

    try:
        result = await LaboratoryService(session=session).all(
            paginator=paginator
        )
    except (NotFoundError, DatabaseError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result


@router.get("/{id}")
@log_decorator(logging.INFO)
async def get_laboratory(
    id: Annotated[int, Path(..., gt=0)], session=Depends(get_db)
) -> SLaboratory:
    """
    Router returns laboratory by id
    
    role: user, admin
    """

    try:
        result = await LaboratoryService(session=session).get(id=id)
    except (NotFoundError, DatabaseError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=f"{e.detail}")
    return result


@router.post("")
@log_decorator(logging.INFO)
async def create_laboratory(
    data: SCreateLaboratory, session=Depends(get_db)
) -> SLaboratory:
    """
    Router creates laboratory
    
    role: admin
    """

    try:
        result = await LaboratoryService(session=session).create(
            name=data.name, country_id=data.country_id
        )
    except (NotFoundError, AlreadyExistsError, DatabaseError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result


@router.patch("/{id}")
@log_decorator(logging.INFO)
async def update_laboratory(
    data: SUpdateLaboratory,
    id: Annotated[int, Path(..., gt=0)],
    session=Depends(get_db),
) -> SLaboratory:
    """
    Router updates laboratory by id
    
    role: admin
    """

    try:
        result = await LaboratoryService(session=session).update(
            id=id, data=data.model_dump(exclude_none=True)
        )
    except (NotFoundError, AlreadyExistsError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result
