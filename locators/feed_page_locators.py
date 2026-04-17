from selenium.webdriver.common.by import By


class FeedPageLocators:
    FEED_PAGE_MARKER = (
        By.XPATH,
        ".//*[contains(text(), 'Лента заказов') or contains(text(), 'Выполнено за все время') or contains(text(), 'Выполнено за сегодня')]"
    )

    TOTAL_DONE_COUNTER = (
        By.XPATH,
        ".//*[contains(text(), 'Выполнено за все время')]/following-sibling::*[1]"
    )

    TODAY_DONE_COUNTER = (
        By.XPATH,
        ".//*[contains(text(), 'Выполнено за сегодня')]/following-sibling::*[1]"
    )

    READY_SECTION = (
        By.XPATH,
        ".//*[contains(text(), 'Готовы')]"
    )

    IN_PROGRESS_SECTION = (
        By.XPATH,
        ".//*[contains(text(), 'В работе')]"
    )

    IN_PROGRESS_NUMBERS = (
        By.XPATH,
        ".//*[contains(text(), 'В работе')]/following::*[self::li or self::p or self::span][string-length(normalize-space()) > 0]"
    )