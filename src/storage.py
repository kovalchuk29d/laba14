"""Сховище даних та логіка роботи з колекцією цитат."""

import random

from src.models import Quote, QuoteCreate

INITIAL_QUOTES: list[dict[str, str]] = [
    {
        "text": "Борітеся — поборете! Вам Бог помагає!",
        "author": "Тарас Шевченко",
        "category": "Мотивація",
    },
    {
        "text": "Хто не знає свого минулого, той не вартий майбутнього.",
        "author": "Максим Рильський",
        "category": "Історія",
    },
    {
        "text": "Уява важливіша за знання, адже знання обмежені.",
        "author": "Альберт Ейнштейн",
        "category": "Наука",
    },
    {
        "text": "Єдиний спосіб робити велику роботу — любити те, що робиш.",
        "author": "Стів Джобс",
        "category": "Успіх",
    },
    {
        "text": "Не бійся заглядати у словник: це пишний яр, а не сумне провалля.",
        "author": "Максим Рильський",
        "category": "Освіта",
    },
    {
        "text": "Життя — це те, що з тобою відбувається, поки ти будуєш плани.",
        "author": "Джон Леннон",
        "category": "Філософія",
    },
]


class QuoteRepository:
    """Репозиторій для зберігання та пошуку цитат у пам'яті."""

    def __init__(
        self, initial_data: list[dict[str, str]] | None = None
    ) -> None:
        """Ініціалізує сховище початковим набором цитат."""
        self._quotes: list[Quote] = []
        self._next_id: int = 1
        data = initial_data if initial_data is not None else INITIAL_QUOTES
        for item in data:
            self.add(QuoteCreate(**item))

    def get_all(
        self,
        category: str | None = None,
        author: str | None = None,
    ) -> list[Quote]:
        """Повертає список цитат із опціональною фільтрацією."""
        results = self._quotes
        if category:
            cat_lower = category.strip().lower()
            results = [
                q for q in results if q.category.lower() == cat_lower
            ]
        if author:
            author_lower = author.strip().lower()
            results = [
                q for q in results if author_lower in q.author.lower()
            ]
        return results

    def get_random(
        self,
        category: str | None = None,
        author: str | None = None,
    ) -> Quote | None:
        """Повертає випадкову цитату з урахуванням фільтрів."""
        filtered = self.get_all(category=category, author=author)
        if not filtered:
            return None
        return random.choice(filtered)

    def get_by_id(self, quote_id: int) -> Quote | None:
        """Повертає цитату за її ідентифікатором або None."""
        for quote in self._quotes:
            if quote.id == quote_id:
                return quote
        return None

    def add(self, quote_data: QuoteCreate) -> Quote:
        """Додає нову цитату до сховища та повертає її."""
        new_quote = Quote(
            id=self._next_id,
            text=quote_data.text.strip(),
            author=quote_data.author.strip(),
            category=quote_data.category.strip(),
        )
        self._quotes.append(new_quote)
        self._next_id += 1
        return new_quote


default_repository = QuoteRepository()