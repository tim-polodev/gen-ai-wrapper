
from fastapi import FastAPI, Depends
from app.api.v1 import ai_router
from app.deps import validate_auth_token
from app.utils.rate_limiter import limiter
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

app = FastAPI()

# Add the rate limiter middleware
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

# Exception handler for rate limit exceeded
@app.exception_handler(RateLimitExceeded)
async def rate_limit_exceeded_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"detail": "Too many requests, please try again later."}
    )

app.include_router(ai_router.router, dependencies=[Depends(validate_auth_token)])

@app.get("/")
async def root():
    return {"message": "Hello World"}
