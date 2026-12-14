from dataclasses import dataclass


@dataclass
class User:
    name: str
    is_admin: bool
    is_active: bool


def find_first_active_admin(users: list[User]) -> User | None:
    found = None
    for user in users:
        if user.is_admin and user.is_active:
            if found is None:
                found = user
    return found
