"""Move this fork's activity types out of upstream's id range

Revision ID: 3a9d5c7e1b48
Revises: b6cf67a93d94
Create Date: 2026-12-18 00:00:00.000000

Upstream v0.22 stores Multisport as activity type 48, which this fork gave to Rock climbing (48 to 52 were rock
climbing, bouldering, mountaineering, indoor climbing and dog walk). The fork's types now start at 1000, away from
upstream's ids. This revision renumbers the activities stored with the old ids. It runs after the upstream upgrade
gates and before the upstream revision that deletes every activity of type 48.
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "3a9d5c7e1b48"
down_revision: str | None = "b6cf67a93d94"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

#: How far each of the fork's types moves: rock climbing 48 to 1000, up to dog walk 52 to 1004.
_OFFSET = 952


def upgrade() -> None:
    """Renumber the fork's activity types."""
    op.execute(
        sa.text(
            "UPDATE activities SET activity_type = activity_type + :offset WHERE activity_type BETWEEN 48 AND 52"
        ).bindparams(offset=_OFFSET)
    )


def downgrade() -> None:
    """Give the fork's activity types their old ids back."""
    op.execute(
        sa.text(
            "UPDATE activities SET activity_type = activity_type - :offset WHERE activity_type BETWEEN 1000 AND 1004"
        ).bindparams(offset=_OFFSET)
    )
