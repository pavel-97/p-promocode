import logging
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query

from src.core.logger import log_decorator, logger
from src.database import get_db
from src.dependencies import get_user_id
from src.exceptions import DatabaseError, NotFoundError, PromocodeError
from src.pyds.paginator import (
    SPaginator,
    SPaginatorOrderByField,
    SPaginatorResponse,
)
from src.pyds.promocode import (
    SDeletePromocode,
    SGivePromocode,
    SPromocode,
    SUserPromocode,
)
from src.services.promocode import PromocodeOrderByService, PromocodeService

router = APIRouter(
    prefix="/promocode",
    tags=["promocode"],
)


@router.get("/{id}")
@log_decorator(logging.INFO)
async def get_promocode(
    id: Annotated[int, Path(..., gt=0)], session=Depends(get_db)
) -> SPromocode:
    """
    Router returns prmocode by id
    
    role: admin
    """

    try:
        result = await PromocodeService(session=session).get(id=id)
    except (NotFoundError, DatabaseError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=f"{e.detail}")
    return result


@router.get("")
@log_decorator(logging.INFO)
async def get_promocodes(
    paginator: Annotated[SPaginator, Query()], session=Depends(get_db)
) -> SPaginatorResponse[SPromocode]:
    """
    Router returns promocodes
    
    role: admin
    """

    try:
        result = await PromocodeService(session=session).all(
            paginator=paginator
        )
    except (DatabaseError,) as e:
        logger.error(e._detail)
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result


@router.get("/order_by/")
@log_decorator(logging.INFO)
async def get_promocodes_order_by(
    paginator: Annotated[SPaginatorOrderByField, Query()],
    session=Depends(get_db),
) -> SPaginatorResponse[SPromocode]:
    """
    Router return promocodes order by
    
    role: admin
    """

    try:
        result = await PromocodeOrderByService(session=session).all(
            paginator=paginator
        )
    except (DatabaseError,) as e:
        logger.error(e._detail)
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result


@router.delete("/{id}")
@log_decorator(logging.INFO)
async def delete_promocode(
    id: Annotated[int, Path(..., gt=0)], session=Depends(get_db)
) -> SDeletePromocode:
    """
    Router deletes promocode by id
    
    role: admin
    """

    try:
        result = await PromocodeService(session=session).delete(id=id)
    except (NotFoundError, DatabaseError) as e:
        logger.error(f"{e._detail}")
        raise HTTPException(status_code=e.status, detail=e.detail)
    return result


@router.post("")
@log_decorator(logging.INFO)
async def give_promocode(
    data: SGivePromocode, user_id=Depends(get_user_id), session=Depends(get_db)
) -> SPromocode:
    """
    Router gives promocode user
    
    role: user, admin
    """

    try:
        result = await PromocodeService(session=session).give_promocode(
            user_id=user_id, data=data.model_dump(exclude_none=True)
        )
    except (PromocodeError, NotFoundError) as e:
        logger.error(e._detail)
        raise HTTPException(
            status_code=e.status, detail=e.detail, headers={"X-Code": "1202"}
        )
    return result


@router.get("/user/{user_id}")
async def get_user_promocode(
    user_id=Depends(get_user_id), session=Depends(get_db)
) -> SUserPromocode:
    """
    Router returns promocodes user
    
    role: user
    """

    try:
        results = await PromocodeService(session=session).get_user_promocode(
            user_id=user_id
        )
    except (DatabaseError, NotFoundError) as e:
        logger.error(e._detail)
        raise HTTPException(status_code=e.status, detail=e.detail)
    return results
