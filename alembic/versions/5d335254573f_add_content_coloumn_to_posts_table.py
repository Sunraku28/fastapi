"""add content coloumn to posts table

Revision ID: 5d335254573f
Revises: 8ff75b3b57c0
Create Date: 2026-12-19 15:24:54.026987

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5d335254573f'
down_revision: Union[str, Sequence[str], None] = '8ff75b3b57c0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String, nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts','content')
    pass
