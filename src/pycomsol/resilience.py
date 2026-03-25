import time
from functools import wraps
from pycomsol.logger import logger

def retry(tries=3, delay=5):
    """
    Retry decorator with exponential backoff or constant delay.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, tries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    logger.warning(f"Attempt {attempt}/{tries} failed for {func.__name__}: {e}")
                    if attempt < tries:
                        logger.info(f"Retrying in {delay} seconds...")
                        time.sleep(delay)
            logger.error(f"All {tries} attempts failed for {func.__name__}.")
            raise last_exception
        return wrapper
    return decorator
