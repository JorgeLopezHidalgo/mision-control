from fastapi import Header, HTTPException, status
import config.settings as settings


def require_api_key(x_api_key: str | None = Header(None)):
    if x_api_key is None or x_api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )
