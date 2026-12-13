from dataclasses import dataclass
from uuid import uuid4
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class LoginUser:
    username: str
    password: str
    name: str | None = None
    account_id: str | None = None


class LoginExpectedResults:
    ACCOUNT_OVERVIEW_TITLE = "Accounts Overview"
    INVALID_CREDENTIALS_MESSAGE = "The username and password could not be verified."
    EMPTY_CREDENTIALS_MESSAGE = "Please enter a username and password."


SUCCESS_LOGIN_USER = LoginUser(
    username="h.ct01.topaz",
    password="123456",
    name="Topaz Login Success",
    account_id="13566"
)

WRONG_PASSWORD_USER = replace(
    SUCCESS_LOGIN_USER,
    password="invalid_password"
)

UNKNOWN_LOGIN_USER = LoginUser(
    username=f"unknown_{uuid4().hex}", #esse usuário nunca vai existir.
    password="cth03.topaz"
)