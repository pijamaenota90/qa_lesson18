import allure
import time
from selene import browser, have

class TestCart:
    @allure.title("Добавить товар в корзину через API")
    def test_add_product_to_cart_via_api(self, cart_page, get_auth_cookie, authenticated_browser):
        response = cart_page.add_product_to_cart(
            cookie=get_auth_cookie
        )
        assert response.status_code == 200
        assert response.json()["success"] == True
        cart_page.clear_cart()

    @allure.title("Проверить корзину через UI")
    def test_add_product_and_check_name_in_cart(self, cart_page, get_auth_cookie, authenticated_browser):
        cart_page.add_product_to_cart(
            cookie=get_auth_cookie,
            quantity=1
        )
        time.sleep(3)
        cart_page.open_cart()
        browser.element(".product-name").should(have.text('Smartphone'))
        cart_page.clear_cart()

    @allure.title("Добавить три одинаковых товара через API и проверить их цену")
    def test_add_three_products_and_check_price(self, cart_page, get_auth_cookie, authenticated_browser):
        quantity = 3
        response = cart_page.add_product_to_cart(
            cookie=get_auth_cookie,
            quantity=quantity
        )
        assert response.status_code == 200
        assert response.json()["success"] == True

        time.sleep(3)
        cart_page.open_cart()
        ##cart_price = cart_page.get_product_price_from_input()
        browser.element(".product-subtotal").should(have.text('300.00'))
        ##assert cart_price == 300.00

        cart_page.clear_cart()

