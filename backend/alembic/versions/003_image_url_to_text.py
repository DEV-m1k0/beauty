from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "003"
down_revision: Union[str, None] = "002"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column("services", "image_url", type_=sa.Text(), existing_type=sa.String(500))


def downgrade() -> None:
    op.alter_column("services", "image_url", type_=sa.String(500), existing_type=sa.Text())
