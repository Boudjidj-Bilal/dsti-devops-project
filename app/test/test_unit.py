import pytest
from pydantic import ValidationError

from src.models import UserCreate, UserUpdate


def test_user_create_valid():
    """Valid payload should create a UserCreate model."""
    user = UserCreate(
        username="jdoe",
        email="jdoe@example.com",
        full_name="John Doe",
    )

    assert user.username == "jdoe"
    assert user.email == "jdoe@example.com"
    assert user.full_name == "John Doe"


def test_user_create_missing_fields():
    """Missing required fields should raise ValidationError."""
    with pytest.raises(ValidationError):
        UserCreate(username="jdoe")


def test_user_create_invalid_email():
    """Invalid email format should raise ValidationError."""
    with pytest.raises(ValidationError):
        UserCreate(
            username="jdoe",
            email="not-an-email",
            full_name="John Doe",
        )


def test_user_create_username_too_short():
    """Username shorter than 3 characters should raise ValidationError."""
    with pytest.raises(ValidationError):
        UserCreate(
            username="ab",
            email="jdoe@example.com",
            full_name="John Doe",
        )


def test_user_update_partial():
    """UserUpdate should allow updating only a subset of fields."""
    update = UserUpdate(full_name="Jane Doe")

    assert update.model_dump(exclude_unset=True) == {"full_name": "Jane Doe"}
    assert update.username is None
    assert update.email is None