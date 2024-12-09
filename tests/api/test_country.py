from httpx import AsyncClient


async def test_get_countries(ac: AsyncClient):
    response = await ac.get("/country")
    assert response.status_code == 200


async def test_get_country_by_id_not_found_error(ac: AsyncClient):
    response = await ac.get("/country/2")
    assert response.status_code == 404


async def test_get_country_by_id_invalide_id(ac: AsyncClient):
    response = await ac.get("/country/0")
    assert response.status_code == 422


async def test_create_country(ac: AsyncClient):
    response = await ac.post(
                        "/country",
                        json={
                            "name": "Test_name"
                        })
    assert response.status_code == 200


async def test_create_already_exists_country(ac: AsyncClient):
    response = await ac.post(
                        "/country",
                        json={
                            "name": "Test_name"
                        })
    assert response.status_code == 400


"""--------------------------------------------------------------------------"""


async def test_update_country(ac: AsyncClient):
    response = await ac.patch(
                            "/country/1",
                            json={
                                "name": "Test_name1"
                            }
                            )
    assert response.status_code == 200


async def test_update_country(ac: AsyncClient):
    response = await ac.patch(
                            "/country/1",
                            json={
                                "name": "Test_name1"
                            }
                            )
    assert response.status_code == 200


"""--------------------------------------------------------------------------"""
