import uuid
from datetime import UTC, datetime, timedelta

import pytest

from tests._factories.users import make_user

USER_ID = uuid.UUID("00000000-0000-4000-8000-000000000007")
OTHER_USER_ID = uuid.UUID("00000000-0000-4000-8000-000000000008")


@pytest.fixture
def db(db):
    """The database session with the two users the live tracking tests act as."""
    for user_id in (USER_ID, OTHER_USER_ID):
        make_user(db, id=user_id)
    return db


@pytest.fixture
def now():
    return datetime.now(UTC)


def point(at: datetime, lat: float = 39.0, lon: float = -0.5, **extra):
    import modules.live_tracking.schema as live_tracking_schema

    return live_tracking_schema.LivePointIn(recorded_at=at, latitude=lat, longitude=lon, **extra)


def push(points):
    import modules.live_tracking.schema as live_tracking_schema

    return live_tracking_schema.LivePointsPush(points=points)


def track(now: datetime, count: int = 3):
    base = now - timedelta(seconds=count * 10)
    return [point(base + timedelta(seconds=10 * i), 39.0 + i * 0.001, -0.5, heart_rate=120 + i) for i in range(count)]
