from httpx import AsyncClient


async def test_get_laboratories(ac: AsyncClient):
    response = await ac.get("/laboratory")
    assert response.status_code == 200


async def test_get_laboratory(ac: AsyncClient):
    response = await ac.get("/laboratory/1")
    assert response.status_code == 404


async def test_get_laboratory_invalid_id_error(ac: AsyncClient):
    response = await ac.get("/laboratory/0")
    assert response.status_code == 422


async def test_create_laboratiry(ac: AsyncClient):
    response = await ac.post("/laboratory",
                             json={
                                 "name": "laba-1",
                                 "country_id": 1
                             })
    print("-->", response.json())
    assert response.status_code == 200


async def test_create_already_exists_laboratiry(ac: AsyncClient):
    response = await ac.post("/laboratory",
                             json={
                                 "name": "laba-1",
                                 "country_id": 1
                             })
    assert response.status_code == 400


"""--------------------------------------------------------------------------"""


async def test_update_laboratiry(ac: AsyncClient):
    response = await ac.patch("/laboratory/1",
                             json={
                                 "name": "laba-3",
                                 "country": "Test_name_city_2"
                             })
    assert response.status_code == 200


async def test_update_laboratiry(ac: AsyncClient):
    response = await ac.patch("/laboratory/1",
                             json={
                                 "name": "laba-1",
                                #  "city": "Test_name_city_2"
                             })
    assert response.status_code == 200


"""--------------------------------------------------------------------------"""
