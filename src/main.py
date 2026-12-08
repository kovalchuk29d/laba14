from fastapi import Depends, FastAPI, HTTPException, Query, status

from src.models import Quote, QuoteCreate
from src.storage import QuoteRepository, default_repository

app = FastAPI(
    title="Famous Quotes REST API",
    description="API для генерації, пошуку та додавання цитат відомих людей.",
    version="1.0.0",
)


def get_repository() -> QuoteRepository:
    """Повертає екземпляр репозиторію цитат (Dependency Injection)."""
    return default_repository


@app.get("/", tags=["Загальне"])
def read_root() -> dict[str, str]:
    """Перевірка працездатності сервісу."""
    return {
        "service": "Famous Quotes REST API",
        "status": "running",
        "docs": "/docs",
    }


@app.get(
    "/api/v1/quotes/random",
    response_model=Quote,
    tags=["Цитати"],
    summary="Отримати випадкову цитату",
)
def get_random_quote(
    category: str | None = Query(
        default=None, description="Фільтр за категорією"
    ),
    author: str | None = Query(
        default=None, description="Фільтр за ім'ям автора"
    ),
    repo: QuoteRepository = Depends(get_repository),
) -> Quote:
    """Повертає випадкову цитату з бази (або відфільтрованої вибірки)."""
    quote = repo.get_random(category=category, author=author)
    if quote is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Цитат за вказаними критеріями не знайдено.",
        )
    return quote


@app.get(
    "/api/v1/quotes",
    response_model=list[Quote],
    tags=["Цитати"],
    summary="Отримати список цитат",
)
def list_quotes(
    category: str | None = Query(
        default=None, description="Фільтр за категорією"
    ),
    author: str | None = Query(
        default=None, description="Фільтр за ім'ям автора"
    ),
    repo: QuoteRepository = Depends(get_repository),
) -> list[Quote]:
    """Повертає всі цитати або список за заданими параметрами."""
    return repo.get_all(category=category, author=author)


@app.get(
    "/api/v1/quotes/{quote_id}",
    response_model=Quote,
    tags=["Цитати"],
    summary="Отримати цитату за ID",
)
def get_quote_by_id(
    quote_id: int,
    repo: QuoteRepository = Depends(get_repository),
) -> Quote:
    """Повертає конкретну цитату за її унікальним ID."""
    quote = repo.get_by_id(quote_id)
    if quote is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Цитату з ID={quote_id} не знайдено.",
        )
    return quote


@app.post(
    "/api/v1/quotes",
    response_model=Quote,
    status_code=status.HTTP_201_CREATED,
    tags=["Цитати"],
    summary="Додати нову цитату",
)
def create_quote(
    payload: QuoteCreate,
    repo: QuoteRepository = Depends(get_repository),
) -> Quote:
    """Створює та зберігає нову цитату відомого діяча."""
    return repo.add(payload)