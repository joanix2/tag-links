import os

# Settings are read at import time: give unit runs harmless defaults
# (real values from the environment or .env always win).
os.environ.setdefault("NEO4J_URI", "bolt://localhost:7687")
os.environ.setdefault("NEO4J_USER", "neo4j")
os.environ.setdefault("NEO4J_PASSWORD", "unit-tests-only")
os.environ.setdefault("SECRET_KEY", "unit-tests-only-secret-key-0123456789")

import os

import pytest  # noqa: E402
from fastapi.testclient import TestClient
from neo4j import GraphDatabase

from main import app
from src.config import get_settings

settings = get_settings()


@pytest.fixture(scope="session")
def test_db():
    """Setup test database connection"""
    driver = GraphDatabase.driver(
        settings.NEO4J_URI,
        auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
    )

    yield driver

    # Cleanup after all tests
    with driver.session() as session:
        session.run("MATCH (n) DETACH DELETE n")

    driver.close()


@pytest.fixture(scope="function")
def client():
    """Create a test client"""
    return TestClient(app)


@pytest.fixture(scope="function", autouse=True)
def clean_db(request):
    """Clean the database around each test, except tests marked `unit`.

    Unit tests never touch Neo4j, so they run without a database.
    """
    if request.node.get_closest_marker("unit"):
        yield
        return
    test_db = request.getfixturevalue("test_db")
    with test_db.session() as session:
        session.run("MATCH (n) DETACH DELETE n")
    yield
    # Clean after test as well
    with test_db.session() as session:
        session.run("MATCH (n) DETACH DELETE n")
