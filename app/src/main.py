import json
import uuid

import redis
from fastapi import Depends, FastAPI, HTTPException, Response, status
from redis.exceptions import RedisError

from src.config import settings
from src.database import check_redis_connection, get_redis_client
from src.models import HealthResponse, UserCreate, UserResponse, UserUpdate

app = FastAPI(
    title=settings.app_name,
    description="RESTful User CRUD API built with FastAPI and Redis for the DSTI DevOps project.",
    version=settings.app_version,
)

USER_KEY_PREFIX = "user:"


def _user_key(user_id: str) -> str:
    return f"{USER_KEY_PREFIX}{user_id}"


@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["Health"],
    summary="Check API and Redis health",
)
def health_check(
    response: Response,
    db: redis.Redis = Depends(get_redis_client),
) -> HealthResponse:
    if check_redis_connection(db):
        return HealthResponse(
            status="ok",
            database="connected",
            version=settings.app_version,
        )

    response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return HealthResponse(
        status="error",
        database="disconnected",
        version=settings.app_version,
    )


@app.post(
    "/users",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Users"],
    summary="Create a new user",
)
def create_user(
    payload: UserCreate,
    db: redis.Redis = Depends(get_redis_client),
) -> UserResponse:
    user_id = str(uuid.uuid4())
    user = UserResponse(id=user_id, **payload.model_dump())
    try:
        db.set(_user_key(user_id), json.dumps(user.model_dump()))
    except RedisError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc
    return user


@app.get(
    "/users",
    response_model=list[UserResponse],
    tags=["Users"],
    summary="List all users",
)
def list_users(
    db: redis.Redis = Depends(get_redis_client),
) -> list[UserResponse]:
    try:
        keys = sorted(db.keys(f"{USER_KEY_PREFIX}*"))
        raw_users = [db.get(key) for key in keys]
    except RedisError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc
    return [UserResponse(**json.loads(data)) for data in raw_users if data]


@app.get(
    "/users/{user_id}",
    response_model=UserResponse,
    tags=["Users"],
    summary="Get a user by ID",
)
def get_user(
    user_id: str,
    db: redis.Redis = Depends(get_redis_client),
) -> UserResponse:
    try:
        data = db.get(_user_key(user_id))
    except RedisError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc
    if not data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return UserResponse(**json.loads(data))


@app.put(
    "/users/{user_id}",
    response_model=UserResponse,
    tags=["Users"],
    summary="Update an existing user",
)
def update_user(
    user_id: str,
    payload: UserUpdate,
    db: redis.Redis = Depends(get_redis_client),
) -> UserResponse:
    try:
        existing_data = db.get(_user_key(user_id))
        if not existing_data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        user_dict = json.loads(existing_data)
        updates = payload.model_dump(exclude_unset=True)
        user_dict.update(updates)
        updated_user = UserResponse(**user_dict)
        db.set(_user_key(user_id), json.dumps(updated_user.model_dump()))
    except RedisError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc
    return updated_user


@app.delete(
    "/users/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Users"],
    summary="Delete a user",
)
def delete_user(
    user_id: str,
    db: redis.Redis = Depends(get_redis_client),
) -> Response:
    try:
        deleted = db.delete(_user_key(user_id))
    except RedisError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)