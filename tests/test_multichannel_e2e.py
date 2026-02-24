import pytest
from httpx import AsyncClient

BASE_URL = "http://localhost:8000"


@pytest.fixture
async def client():
    async with AsyncClient(base_url=BASE_URL, timeout=30.0) as ac:
        yield ac


class TestHealth:
    @pytest.mark.asyncio
    async def test_health(self, client):
        r = await client.get("/health")
        assert r.status_code == 200
        assert r.json()["status"] == "healthy"


class TestWebForm:
    @pytest.mark.asyncio
    async def test_submit_success(self, client):
        r = await client.post("/support/submit", json={
            "name": "Test User", "email": "test@example.com",
            "subject": "Help with API integration",
            "category": "technical",
            "message": "I need help setting up the API authentication for our integration."
        })
        assert r.status_code == 201
        assert "ticket_id" in r.json()

    @pytest.mark.asyncio
    async def test_validation_fails(self, client):
        r = await client.post("/support/submit", json={
            "name": "A", "email": "not-email", "subject": "Hi",
            "category": "invalid", "message": "Short"
        })
        assert r.status_code == 422

    @pytest.mark.asyncio
    async def test_ticket_not_found(self, client):
        r = await client.get("/support/ticket/00000000-0000-0000-0000-000000000000")
        assert r.status_code == 404

    @pytest.mark.asyncio
    async def test_categories(self, client):
        r = await client.get("/support/categories")
        assert r.status_code == 200
        assert len(r.json()["categories"]) >= 4


class TestMetrics:
    @pytest.mark.asyncio
    async def test_channel_metrics(self, client):
        r = await client.get("/metrics/channels")
        assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_summary_metrics(self, client):
        r = await client.get("/metrics/summary")
        assert r.status_code == 200
        assert "total_conversations" in r.json()
