from typing import Any

from fastapi import status
from sqlalchemy.exc import SQLAlchemyError


class NotFoundError(Exception):
    def __init__(self, _detail, detail, *args: object) -> None:
        super().__init__(*args)
        self.status = status.HTTP_404_NOT_FOUND
        self.detail = {
            "code": 1208,
            "message": f"Not found {detail} with your params"
            }
        self._detail = _detail


class AlreadyExistsError(Exception):
    def __init__(self, _detail, detail, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.status = status.HTTP_400_BAD_REQUEST
        self.detail = {
            "code": 1210,
            "message": f"Object {detail} already exists with like params"
            }
        self._detail = _detail


class UnvalidTableError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)
        self.status = status.HTTP_400_BAD_REQUEST
        self.detail = {
            "code": 1211,
            "message": "Unvalid table"
            }
        self._detail = f"{self}"


class DatabaseError(SQLAlchemyError):
    def __init__(self, *arg: Any, **kw: Any) -> None:
        super().__init__(*arg, **kw)
        self.status = status.HTTP_500_INTERNAL_SERVER_ERROR
        self.detail = {
            "code": 1209,
            "message": "Something wrong..."
            }
        self._detail = f"{self}"


class PromocodeError(Exception):
    def __init__(self, _detail, detail: str = '', *args) -> None:
        super().__init__(*args)
        self.status = status.HTTP_423_LOCKED
        self.detail = {
            "code": 1202,
            "message": "You have got valid promocodes, use them."
            }
        self._detail = f"{_detail}"
