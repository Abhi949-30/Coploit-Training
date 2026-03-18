import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
@pytest.mark.integration
async def test_get_task_status_existing_task_returns_status() -> None:
async with AsyncClient(app=app, base_url="http://test") as client:
resp = await client.get("/task/1/status")
assert resp.status_code == 200
body = resp.json()
assert body["task_id"] == "1"
assert body["status"] in {"pending", "in_progress", "complete"}
@pytest.mark.asyncio
@pytest.mark.integration
async def test_get_task_status_unknown_task_returns_404() -> None:
async with AsyncClient(app=app, base_url="http://test") as client:
resp = await client.get("/task/999/status")
assert resp.status_code == 404
assert resp.json()["detail"] == "Task not found"


@pytest.fixture
async def task_fixture() -> dict:
    """Fixture to create a test task before each test."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/task", json={"title": "Test Task"})
        assert response.status_code == 201
        return response.json()


@pytest.mark.asyncio
@pytest.mark.integration
async def test_get_task_status_existing_task_with_fixture(task_fixture: dict) -> None:
    task_id = task_fixture["task_id"]
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.get(f"/task/{task_id}/status")
        assert resp.status_code == 200
        body = resp.json()
        assert body["task_id"] == str(task_id)
        assert body["status"] in {"pending", "in_progress", "complete"}