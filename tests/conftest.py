import pytest, asyncio, os
os.environ["ENVIRONMENT"] = "development"
os.environ["OPENAI_API_KEY"] = "test-key-for-unit-tests"
os.environ["DATABASE_URL"] = "postgresql://fte_user:fte_password_dev@localhost:5432/fte_db"
os.environ["KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()
