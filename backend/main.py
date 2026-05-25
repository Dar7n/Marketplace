from fastapi import APIRouter, Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import models, schemas
from .auth import create_access_token, get_current_user, hash_password, verify_password
from .database import Base, engine, get_db


app = FastAPI(title="MarketHub API")
auth_router = APIRouter(prefix="/auth", tags=["auth"])

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


DEFAULT_PRODUCTS = [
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


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

    db = next(get_db())
    try:
        if db.query(models.Product).count() == 0:
            db.add_all(models.Product(**product) for product in DEFAULT_PRODUCTS)
            db.commit()
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}


@auth_router.post(
    "/register",
    response_model=schemas.UserRead,
    status_code=status.HTTP_201_CREATED,
)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = (
        db.query(models.User).filter(models.User.username == user.username).first()
    )
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered",
        )

    db_user = models.User(
        username=user.username,
        hashed_password=hash_password(user.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@auth_router.post("/login", response_model=schemas.Token)
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return {"access_token": create_access_token(db_user.username), "token_type": "bearer"}


@auth_router.get("/me", response_model=schemas.UserRead)
def read_me(current_user: models.User = Depends(get_current_user)):
    return current_user


app.include_router(auth_router)

app.add_api_route(
    "/register",
    register,
    methods=["POST"],
    response_model=schemas.UserRead,
    status_code=status.HTTP_201_CREATED,
    include_in_schema=False,
)
app.add_api_route(
    "/login",
    login,
    methods=["POST"],
    response_model=schemas.Token,
    include_in_schema=False,
)
app.add_api_route(
    "/me",
    read_me,
    methods=["GET"],
    response_model=schemas.UserRead,
    include_in_schema=False,
)


@app.get("/products", response_model=list[schemas.ProductRead])
def list_products(db: Session = Depends(get_db)):
    return db.query(models.Product).order_by(models.Product.id.asc()).all()


@app.post(
    "/products",
    response_model=schemas.ProductRead,
    status_code=status.HTTP_201_CREATED,
)
def add_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
