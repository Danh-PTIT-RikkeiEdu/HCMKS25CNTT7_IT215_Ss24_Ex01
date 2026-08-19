from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from permissions import ROUTE_PERMISSIONS


class RBACMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        allowed_roles = ROUTE_PERMISSIONS.get(path)

        if allowed_roles is not None:
            user_role = request.headers.get("X-User-Role")

            if user_role not in allowed_roles:
                return JSONResponse(
                    status_code=403,
                    content={"error": "Permission Denied"},
                )

        response = await call_next(request)
        return response
