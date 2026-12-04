from playwright.sync_api import Page

class Shop:
    def __init__(self, page: Page):
        self.page = page

    def login(self, username='standard_user', password='secret_sauce'):
        self.page.goto('https://www.saucedemo.com/')
        self.page.locator('[data-test="username"]').fill(username)
        self.page.locator('[data-test="password"]').fill(password)
        self.page.locator('[data-test="login-button"]').click()

    def add_backpack(self):
        self.page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()

    def open_cart(self):
        self.page.locator('[data-test="shopping-cart-link"]').click()
