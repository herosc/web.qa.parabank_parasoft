from core.driver_factory import create_driver
from urllib.parse import urljoin

def before_all(context):
    userdata = context.config.userdata

    context.base_url = userdata["base_url"]
    context.registration_url = urljoin(context.base_url, "register.htm")
    context.register_url = userdata["register_url"]
    context.browser = userdata["browser"]
    context.headless = userdata.getbool("headless")
    context.timeout = userdata.getint("timeout")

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
