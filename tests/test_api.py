import pytest
from fastapi.testclient import TestClient

from src.main import app, get_repository
from src.storage import QuoteRepository


@pytest.fixture()
def client() -> TestClient:
    """Створює тестовий клієнт з ізольованим сховищем для кожного тесту."""
    test_repo = QuoteRepository()
    app.dependency_overrides[get_repository] = lambda: test_repo
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_read_root(client: TestClient) -> None:
    """Перевіряє доступність кореневого ендпоінта."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_get_random_quote_success(client: TestClient) -> None:
    """Перевіряє отримання випадкової цитати без фільтрів."""
    response = client.get("/api/v1/quotes/random")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "text" in data
    assert "author" in data
    assert "category" in data


def test_get_random_quote_with_category_filter(client: TestClient) -> None:
    """Перевіряє фільтрацію випадкової цитати за категорією."""
    response = client.get("/api/v1/quotes/random?category=Наука")
    assert response.status_code == 200
    data = response.json()
    assert data["category"] == "Наука"
    assert data["author"] == "Альберт Ейнштейн"


def test_get_random_quote_not_found(client: TestClient) -> None:
    """Перевіряє помилку 404 за відсутності збігів."""
    response = client.get("/api/v1/quotes/random?category=НеіснуючаТема")
    assert response.status_code == 404


def test_list_quotes_and_filter_by_author(client: TestClient) -> None:
    """Перевіряє отримання списку цитат та пошук за автором."""
    all_response = client.get("/api/v1/quotes")
    assert all_response.status_code == 200
    assert len(all_response.json()) == 6

    filtered = client.get("/api/v1/quotes?author=Рильський")
    assert filtered.status_code == 200
    items = filtered.json()
    assert len(items) == 2


def test_get_quote_by_id(client: TestClient) -> None:
    """Перевіряє отримання цитати за валідним та невалідним ID."""
    ok_resp = client.get("/api/v1/quotes/1")
    assert ok_resp.status_code == 200
    assert ok_resp.json()["author"] == "Тарас Шевченко"

    not_found_resp = client.get("/api/v1/quotes/999")
    assert not_found_resp.status_code == 404


def test_create_quote_success_and_validation(client: TestClient) -> None:
    """Перевіряє додавання нової цитати та валідацію вхідних даних."""
    payload = {
        "text": "Кохайтеся, чорнобриві, та не з москалями.",
        "author": "Тарас Шевченко",
        "category": "Література",
    }
    create_resp = client.post("/api/v1/quotes", json=payload)
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["id"] == 7
    assert created["author"] == "Тарас Шевченко"

    invalid_resp = client.post(
        "/api/v1/quotes",
        json={"text": "Ой", "author": "А"},
    )
    assert invalid_resp.status_code == 422