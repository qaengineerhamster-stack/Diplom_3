import functools

import pytest


# Исправление замечания ревью:
# убираем if-else из тестов и выносим логику xfail в декоратор.
def xfail_for_browser(browser_name, reason):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            driver = kwargs.get("driver")

            if driver is None:
                for arg in args:
                    if hasattr(arg, "capabilities"):
                        driver = arg
                        break

            if driver and driver.capabilities.get("browserName", "").lower() == browser_name:
                pytest.xfail(reason)

            return func(*args, **kwargs)

        return wrapper

    return decorator