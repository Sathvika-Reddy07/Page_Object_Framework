import functools
import os
from datetime import datetime

def capture_screenshot_on_fail(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        driver = args[0].driver
        try:
            return func(*args, **kwargs)
        except Exception as e:
            os.makedirs("output/screenshots", exist_ok=True)
            filename = f"output/screenshots/{func.__name__}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            driver.save_screenshot(filename)
            print(f"Screenshot saved: {filename}")
            raise e
    return wrapper