import os
from fastapi import Header, HTTPException

AUTH_API_URL = os.getenv("AUTH_API_URL", "")

ADMIN_DATA = {}
ADMIN_API_KEYS = os.getenv("ADMIN_API_KEYS", "")


async def validate_auth_token(
        authorization: str = Header(default=None),
        x_api_key: str = Header(default=None, convert_underscores=True)
):
    if x_api_key in ADMIN_API_KEYS:
        return ADMIN_DATA
    else:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing token"
        )
