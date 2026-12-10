import time
import logging

def retry_publish(publish_function):
    for attempt in range(3):
        try:
            return publish_function()

        except Exception as error:
            logging.error("Publish failed: %s", error)

            if attempt < 2:
                time.sleep(2 ** attempt)

    return None
