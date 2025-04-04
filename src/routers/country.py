import logging
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query

from src.core.logger import log_decorator, logger
from src.database import get_db
from src.exceptions import AlreadyExistsError, DatabaseError, NotFoundError
from src.pyds.country import (
    SCountry,
    SCreateCountry,
    SUpdateCountry,
)
from src.pyds.paginator import SPaginator, SPaginatorResponse
from src.services.country import CounryService

router = APIRouter(
    prefix="/country",
    tags=["country"],
)


@router.get("")
@log_decorator(logging.INFO)
async def get_countries(
    paginator: Annotated[SPaginator, Query()], session=Depends(get_db)
) -> SPaginatorResponse[SCountry]:
    """
    Router returns list countries
    
    role: user, admin
    """

    try:
        result = await CounryService(session=session).all(paginator=paginator)
    except DatabaseError as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result


@router.get("/{id}")
@log_decorator(logging.INFO)
async def get_country(
    id: Annotated[int, Path(..., gt=0)], session=Depends(get_db)
) -> SCountry:
    """
    Router returns country by id
    
    role: user, admin
    """

    try:
        result = await CounryService(session=session).get(id=id)
    except (NotFoundError, DatabaseError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=f"{e.detail}")
    return result


@router.post("")
@log_decorator(logging.INFO)
async def create_country(
    data: SCreateCountry, session=Depends(get_db)
) -> SCountry:
    """
    Router creates country and returns it
    
    role: admin
    """

    try:
        result = await CounryService(session=session).create(name=data.name)
    except (NotFoundError, AlreadyExistsError, DatabaseError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=f"{e.detail}")
    return result


@router.patch("/{id}")
@log_decorator(logging.INFO)
async def update_country(
    data: SUpdateCountry,
    id: Annotated[int, Path(..., gt=0)],
    session=Depends(get_db),
) -> SCountry:
    """
    Router gets country by id and updates
    
    role: admin
    """

    try:
        result = await CounryService(session=session).update(
            id=id, data=data.model_dump(exclude_none=True)
        )
    except (NotFoundError, AlreadyExistsError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result
