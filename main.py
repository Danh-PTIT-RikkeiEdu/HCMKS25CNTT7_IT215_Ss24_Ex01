from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middleware import RBACMiddleware

app = FastAPI()

app.add_middleware(RBACMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://internal.megamart.com"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "Authorization", "X-User-Role"],
)


@app.get("/api/v1/salary/modify")
async def modify_salary():
    return {"message": "Salary data accessed successfully"}


@app.get("/api/v1/system/settings")
async def system_settings():
    return {"message": "System settings accessed successfully"}


@app.get("/api/v1/profile")
async def profile():
    return {"message": "Profile accessed successfully"}
