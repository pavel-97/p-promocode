import pytest

from httpx import AsyncClient


async def test_get_promocode(ac: AsyncClient):
    response = await ac.get("/promocode")
    assert response.status_code == 200


async def test_get_promocode_by_id_not_found_error(ac: AsyncClient):
    response = await ac.get("/promocode/101")
    assert response.status_code == 404


async def test_get_promocode_by_id_invalide_id(ac: AsyncClient):
    response = await ac.get("/promocode/0")
    assert response.status_code == 422
    

async def test_get_promocodes(ac: AsyncClient):
    response = await ac.get("/promocode")
    assert response.status_code == 200
    

@pytest.mark.parametrize("field, order", [
    ("id", "asc"), ("id", "desc"),
    ("laboratory_id", "asc"), ("laboratory_id", "desc"),
    ("discount", "asc"), ("discount", "desc"),
    ("laboratory_name", "asc"), ("laboratory_name", "desc"),
    ("country_name", "asc"), ("country_name", "desc"),
    ("user_id", "asc"), ("user_id", "desc"),
    ])
async def test_get_promocodes_order_by_id(field: str, order: str, ac: AsyncClient):
    response = await ac.get(
        "/promocode/order_by/", 
        params={
            "field": field,
            "order": order,
            }
        )
    assert response.status_code == 200


async def test_delete_promocode(ac: AsyncClient):
    response = await ac.delete("/promocode/1")
    assert response.status_code == 200


async def test_give_promocode(ac: AsyncClient):
    response = await ac.post(
        "/promocode",
        headers={
            "payload": '{"user_id": 1, "exp": 12345679, "iat": 123456789, "sub": "auth", "type": "user", "device_id": "123sad456", "name": "test_name"}'
        },
        json={
            "laboratory_id": 1
            }
        )
    assert response.status_code == 200


@pytest.mark.parametrize("user_id", [i for i in range(1, 10)])
async def test_give_promocode_by_users(user_id, ac: AsyncClient):
    respose = await ac.post(
        "/promocode",
        headers={
            "payload": '{' + f'"user_id": {user_id}' + ', "exp": 12345679, "iat": 123456789, "sub": "auth", "type": "user", "device_id": "123sad456", "name": "test_name"}'
        },
        json={
            "laboratory_id": 1,
        }
        )
    assert respose.status_code in (200, 423)



async def test_give_promocode_by_invalid_laboratory_id(ac: AsyncClient):
    response = await ac.post(
        "/promocode",
        headers={
            "payload": '{"user_id": 1, "exp": 12345679, "iat": 123456789, "sub": "auth", "type": "user", "device_id": "123sad456", "name": "test_name"}'
        },
        json={
            "laboratory_id": 2
            }
        )
    assert response.status_code == 423