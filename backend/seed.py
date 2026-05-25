from sqlalchemy.orm import Session

from . import models
from .database import SessionLocal


PRODUCTS = [
    {
        "title": "Беспроводные наушники Nova",
        "category": "Электроника",
        "price": 8990,
        "rating": 4.8,
        "orders": 1240,
        "badge": "Хит",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=900&q=80",
    },
    {
        "title": "Умная лампа Aura",
        "category": "Дом",
        "price": 3490,
        "rating": 4.6,
        "orders": 820,
        "badge": "Скидка",
        "image": "https://images.unsplash.com/photo-1513506003901-1e6a229e2d15?auto=format&fit=crop&w=900&q=80",
    },
    {
        "title": "Кроссовки Pulse Runner",
        "category": "Спорт",
        "price": 11990,
        "rating": 4.7,
        "orders": 640,
        "badge": "Новинка",
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=900&q=80",
    },
    {
        "title": "Рюкзак City Pack",
        "category": "Одежда",
        "price": 5290,
        "rating": 4.5,
        "orders": 430,
        "badge": "Топ",
        "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&w=900&q=80",
    },
    {
        "title": "Кофеварка Barista Mini",
        "category": "Дом",
        "price": 15990,
        "rating": 4.9,
        "orders": 510,
        "badge": "Премиум",
        "image": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=900&q=80",
    },
    {
        "title": "Смарт-часы Vector",
        "category": "Электроника",
        "price": 12990,
        "rating": 4.7,
        "orders": 930,
        "badge": "Выбор",
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=80",
    },
]


def seed_products(db: Session) -> int:
    product_titles = [product["title"] for product in PRODUCTS]
    existing_titles = {
        title
        for (title,) in db.query(models.Product.title)
        .filter(models.Product.title.in_(product_titles))
        .all()
    }
    products_to_add = [
        models.Product(**product)
        for product in PRODUCTS
        if product["title"] not in existing_titles
    ]

    if products_to_add:
        db.add_all(products_to_add)
        db.commit()

    return len(products_to_add)


def main() -> None:
    db = SessionLocal()
    try:
        added_count = seed_products(db)
        print(f"Seeded {added_count} products.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
