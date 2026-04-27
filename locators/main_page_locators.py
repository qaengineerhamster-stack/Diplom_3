from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_TAB = (
        By.XPATH,
        ".//p[text()='Конструктор']/ancestor::a"
    )
    FEED_TAB = (
        By.XPATH,
        ".//p[text()='Лента Заказов']/ancestor::a"
    )

    CONSTRUCTOR_HEADER = (
        By.XPATH,
        ".//h1[contains(text(),'Соберите бургер')]"
    )
    FEED_HEADER = (
        By.XPATH,
        ".//h1[contains(text(),'Лента заказов')]"
    )

    # Берём конкретные ингредиенты по имени — так стабильнее
    BUN_INGREDIENT = (
        By.XPATH,
        ".//*[text()='Краторная булка N-200i']/ancestor::*[self::a or self::div][1]"
    )
    FILLING_INGREDIENT = (
        By.XPATH,
        ".//*[text()='Биокотлета из марсианской Магнолии']/ancestor::*[self::a or self::div][1]"
    )

    BUN_COUNTER = (
        By.XPATH,
        ".//*[text()='Краторная булка N-200i']/ancestor::*[self::a or self::div][1]//*[contains(@class,'counter_counter__num')]"
    )
    FILLING_COUNTER = (
        By.XPATH,
        ".//*[text()='Биокотлета из марсианской Магнолии']/ancestor::*[self::a or self::div][1]//*[contains(@class,'counter_counter__num')]"
    )

    CONSTRUCTOR_DROP_CONTAINER = (
        By.XPATH,
        ".//section[contains(@class,'BurgerConstructor_basket')]"
    )

    MODAL = (
        By.XPATH,
        ".//div[contains(@class,'Modal_modal_opened')]"
    )
    MODAL_TITLE = (
        By.XPATH,
        ".//h2[contains(text(),'Детали ингредиента')]"
    )
    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        ".//button[contains(@class,'Modal_modal__close')]"
    )

    ORDER_BUTTON = (
        By.XPATH,
        ".//button[text()='Оформить заказ']"
    )
    ORDER_NUMBER = (
        By.XPATH,
        ".//h2[contains(@class,'Modal_modal__title_shadow')]"
    )
    ORDER_MODAL_CLOSE_BUTTON = (
        By.XPATH,
        ".//button[contains(@class,'Modal_modal__close')]"
    )