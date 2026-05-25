"""create users and products

Revision ID: 20260525_0001
Revises:
Create Date: 2026-05-25 00:00:00.000000
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "20260525_0001"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    inspector = sa.inspect(op.get_bind())

    if not inspector.has_table("products"):
        op.create_table(
            "products",
            sa.Column("id", sa.Integer(), nullable=False),
            sa.Column("title", sa.String(length=255), nullable=False),
            sa.Column("category", sa.String(length=120), nullable=False),
            sa.Column("price", sa.Integer(), nullable=False),
            sa.Column("rating", sa.Float(), nullable=False),
            sa.Column("orders", sa.Integer(), nullable=False),
            sa.Column("badge", sa.String(length=80), nullable=False),
            sa.Column("image", sa.String(length=1000), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(
            op.f("ix_products_category"), "products", ["category"], unique=False
        )
        op.create_index(op.f("ix_products_id"), "products", ["id"], unique=False)
    else:
        product_indexes = {
            index["name"] for index in inspector.get_indexes("products")
        }
        if "ix_products_category" not in product_indexes:
            op.create_index(
                op.f("ix_products_category"), "products", ["category"], unique=False
            )
        if "ix_products_id" not in product_indexes:
            op.create_index(op.f("ix_products_id"), "products", ["id"], unique=False)

    if not inspector.has_table("users"):
        op.create_table(
            "users",
            sa.Column("id", sa.Integer(), nullable=False),
            sa.Column("username", sa.String(length=80), nullable=False),
            sa.Column("hashed_password", sa.String(length=255), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(op.f("ix_users_id"), "users", ["id"], unique=False)
        op.create_index(op.f("ix_users_username"), "users", ["username"], unique=True)
    else:
        user_indexes = {index["name"] for index in inspector.get_indexes("users")}
        if "ix_users_id" not in user_indexes:
            op.create_index(op.f("ix_users_id"), "users", ["id"], unique=False)
        if "ix_users_username" not in user_indexes:
            op.create_index(op.f("ix_users_username"), "users", ["username"], unique=True)


def downgrade() -> None:
    inspector = sa.inspect(op.get_bind())

    if inspector.has_table("users"):
        user_indexes = {index["name"] for index in inspector.get_indexes("users")}
        if "ix_users_username" in user_indexes:
            op.drop_index(op.f("ix_users_username"), table_name="users")
        if "ix_users_id" in user_indexes:
            op.drop_index(op.f("ix_users_id"), table_name="users")
        op.drop_table("users")

    if inspector.has_table("products"):
        product_indexes = {
            index["name"] for index in inspector.get_indexes("products")
        }
        if "ix_products_id" in product_indexes:
            op.drop_index(op.f("ix_products_id"), table_name="products")
        if "ix_products_category" in product_indexes:
            op.drop_index(op.f("ix_products_category"), table_name="products")
        op.drop_table("products")
