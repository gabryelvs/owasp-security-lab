import datetime

import jwt

JWT_SECRET = "super-secret-key-change-me"
JWT_ALG = "HS256"


def make_token(payload: dict, *, expires_in: int = 3600) -> str:
    data = dict(payload)
    data["exp"] = datetime.datetime.now(tz=datetime.timezone.utc) + datetime.timedelta(
        seconds=expires_in
    )
    return jwt.encode(data, JWT_SECRET, algorithm=JWT_ALG)
