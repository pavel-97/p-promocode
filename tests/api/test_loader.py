from httpx import AsyncClient


async def test_loader(ac: AsyncClient):
    with open("tests/promocode.csv", "rb") as file:
        response = await ac.post("/loader",
                                files={"file": file},
                                data={
                                    "laboratory_id": 1,
                                    "discount": 15,
                                    "expiration_date": "2026-01-21"
                                    })
        assert response.status_code == 200


async def test_loader_unvalid_laboratory(ac: AsyncClient):
    with open("tests/promocode.csv", "rb") as file:
        response = await ac.post("/loader",
                                files={"file": file},
                                data={
                                    "laboratory_id": 1,
                                    "discount": 15,
                                    "expiration_date": "2026-01-21"
                                    })
        assert response.status_code in (400, 404)
        