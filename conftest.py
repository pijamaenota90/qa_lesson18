import pytest
import requests
from selene import browser


@pytest.fixture(scope="function")
def setup_browser():
    browser.config.base_url = "https://demowebshop.tricentis.com"
    browser.config.window_width = 1920
    browser.config.window_height = 1080
    browser.config.timeout = 10

    yield browser
    browser.quit()


@pytest.fixture
def cart_page(setup_browser):
    from pages.cart_page import CartPage
    return CartPage()


@pytest.fixture
def get_auth_cookie():
    login_data = {
        "Email": "sasha1_00@mail.ru",
        "Password": "12345678"
    }

    session = requests.Session()
    response = session.post(
        "https://demowebshop.tricentis.com/login",
        data=login_data,
        allow_redirects=False
    )

    if response.status_code == 302:
        return session.cookies.get("NOPCOMMERCE.AUTH")
    else:
        pytest.fail("Не удалось авторизоваться")

@pytest.fixture
def authenticated_browser(setup_browser, get_auth_cookie):

    browser.open("/")
    browser.driver.add_cookie({
        "name": "NOPCOMMERCE.AUTH",
        "value": get_auth_cookie,
        "domain": "demowebshop.tricentis.com"
    })
    browser.open("/")
    return browser