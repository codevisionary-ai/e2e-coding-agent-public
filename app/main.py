from fastapi import FastAPI

from app.users import User, find_first_active_admin

app = FastAPI()

USERS = [User(name=f"user-{i}", is_admin=i % 7 == 0, is_active=i % 2 == 0) for i in range(10_000)]


@app.get("/admins/first")
def get_first_active_admin() -> dict[str, str | None]:
    admin = find_first_active_admin(USERS)
    return {"name": admin.name if admin else None}
