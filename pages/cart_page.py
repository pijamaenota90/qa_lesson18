import allure
import requests
from selene import browser
import data
import time

class CartPage:
    @allure.step('Добавляем товар в корзину через API')
    def add_product_to_cart(self, cookie, quantity=1):
        payload = {"addtocart_43.EnteredQuantity": quantity}
        response = requests.post(
            f"{data.BASE_URL}/addproducttocart/details/43/1",
            data=payload,
            cookies={"NOPCOMMERCE.AUTH": cookie}
        )
        return response

    @allure.step('Очищаем корзину через UI')
    def clear_cart(self):
        browser.open("/cart")
        time.sleep(2)
        browser.driver.refresh()
        time.sleep(2)
        browser.element("[name='removefromcart']").click()
        browser.element(".update-cart-button").click()

    @allure.step('Получаем количество товара из input')
    def get_product_price_from_input(self):
        try:
            price_input = browser.element(".product-subtotal")
            price_text = price_input.get().text
            return price_text
        except:
            return 0

    @allure.step('Открываем страницу корзины')
    def open_cart(self):
        browser.open("/cart")
        time.sleep(2)