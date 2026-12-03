import logging
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.abstract_event_listener import AbstractEventListener


class EventSeleniumListener(AbstractEventListener):
    logger = logging.getLogger(__name__)

    def before_find(self, by, value, driver) -> None:
        self.logger.debug("Driver find: by=%s, value=%s", by, value)

    def before_click(self, element, driver) -> None:
        self.logger.debug("Driver click: tag=%s, text='%s'", element.tag_name, element.text)

    def before_change_value_of(self, element, driver) -> None:
        self.logger.debug("Driver change value: tag=%s", element.tag_name)

    def on_exception(self, exception, driver) -> None:
        if isinstance(exception, NoSuchElementException):
            short_msg = exception.msg.splitlines() if exception.msg else str(exception)
            self.logger.debug("Element not found yet: %s", short_msg)
        else:
            self.logger.error("WebDriver exception: %s", getattr(exception, "msg", exception))
