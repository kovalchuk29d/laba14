from pydantic import BaseModel, Field


class QuoteBase(BaseModel):
    """Базова схема цитати."""

    text: str = Field(
        ...,
        min_length=5,
        max_length=500,
        description="Текст цитати",
        examples=["Борітеся — поборете! Вам Бог помагає!"],
    )
    author: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Автор цитати",
        examples=["Тарас Шевченко"],
    )
    category: str = Field(
        default="Загальне",
        min_length=2,
        max_length=50,
        description="Категорія або тема цитати",
        examples=["Мотивація"],
    )


class QuoteCreate(QuoteBase):
    """Схема для створення нової цитати."""


class Quote(QuoteBase):
    """Повна модель цитати з унікальним ідентифікатором."""

    id: int = Field(..., description="Унікальний ідентифікатор цитати")