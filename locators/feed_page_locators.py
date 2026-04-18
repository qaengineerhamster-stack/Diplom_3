from selenium.webdriver.common.by import By


class FeedPageLocators:
    FEED_HEADER = (
        By.XPATH,
        ".//h1[contains(text(),'Лента заказов')]"
    )

    FEED_ORDERS_SECTION = (
        By.XPATH,
        ".//ul[contains(@class,'OrderFeed_list')]"
    )

    TOTAL_DONE_COUNTER = (
        By.XPATH,
        ".//*[contains(text(), 'Выполнено за все время')]/following-sibling::*[1]"
    )

    TODAY_DONE_COUNTER = (
        By.XPATH,
        ".//*[contains(text(), 'Выполнено за сегодня')]/following-sibling::*[1]"
    )

    IN_PROGRESS_HEADER = (
        By.XPATH,
        ".//*[contains(text(), 'В работе')]"
    )

    IN_PROGRESS_SECTION = (
        By.XPATH,
        ".//*[contains(text(), 'В работе')]/parent::*"
    )