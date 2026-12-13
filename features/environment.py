
import os
from dotenv import load_dotenv
from urllib.parse import urljoin
from core.driver_factory import create_driver


def before_all(context):
    load_dotenv()

    userdata = context.config.userdata

    context.test_env = userdata.get(
        "env", os.getenv("TEST_ENV", "public")
    ).strip().lower()

    if context.test_env not in ("local", "public"):
        raise ValueError(
            f"Unsupported environment: {context.test_env}"
        )

    context.base_url = userdata.get(
        "base_url",
        userdata[f"{context.test_env}_url"]
    )

    context.registration_url = urljoin(
        context.base_url, "register.htm"
    )

    context.browser = userdata["browser"]
    context.timeout = userdata.getint("timeout")

    context.headless = (
        userdata.getbool("headless")
        if "headless" in userdata
        else os.getenv("HEADLESS", "false").strip().lower() == "true"
    )

    if context.timeout <= 0:
        raise ValueError("Timeout must be greater than zero")


def before_scenario(context, scenario):
    if "web" not in context.tags:
        return

    context.driver = create_driver(
        browser=context.browser,
        headless=context.headless
    )

    context.add_cleanup(context.driver.quit)
