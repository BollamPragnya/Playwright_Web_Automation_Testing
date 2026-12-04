import pytest
from playwright.sync_api import expect
from pages.shop import Shop

@pytest.fixture
def shop(page):
    return Shop(page)

@pytest.fixture
def logged_in(shop):
    shop.login()
    expect(shop.page).to_have_url('https://www.saucedemo.com/inventory.html')
    return shop

def test_valid_login(logged_in):
    expect(logged_in.page.locator('[data-test="title"]')).to_have_text('Products')

@pytest.mark.parametrize('username,password,message', [
    ('standard_user', 'wrong', 'Username and password do not match'),
    ('', '', 'Username is required'),
    ('standard_user', '', 'Password is required'),
    ('locked_out_user', 'secret_sauce', 'locked out'),
])
def test_invalid_login(shop, username, password, message):
    shop.login(username, password)
    expect(shop.page.locator('[data-test="error"]')).to_contain_text(message)

def test_sort_by_price(logged_in):
    page = logged_in.page
    page.locator('[data-test="product-sort-container"]').select_option('lohi')
    prices = [float(p.replace('$', '')) for p in page.locator('[data-test="inventory-item-price"]').all_text_contents()]
    assert len(prices) > 1
    assert prices == sorted(prices)

def test_add_to_cart(logged_in):
    logged_in.add_backpack()
    expect(logged_in.page.locator('[data-test="shopping-cart-badge"]')).to_have_text('1')
    logged_in.open_cart()
    expect(logged_in.page.locator('[data-test="inventory-item-name"]')).to_have_text('Sauce Labs Backpack')

def test_remove_from_cart(logged_in):
    logged_in.add_backpack()
    logged_in.open_cart()
    page = logged_in.page
    page.locator('[data-test="remove-sauce-labs-backpack"]').click()
    expect(page.locator('[data-test="inventory-item"]')).to_have_count(0)
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_count(0)

def test_checkout(logged_in):
    logged_in.add_backpack()
    logged_in.open_cart()
    page = logged_in.page
    page.locator('[data-test="checkout"]').click()
    page.locator('[data-test="firstName"]').fill('Test')
    page.locator('[data-test="lastName"]').fill('User')
    page.locator('[data-test="postalCode"]').fill('500001')
    page.locator('[data-test="continue"]').click()
    expect(page.locator('[data-test="inventory-item-name"]')).to_have_text('Sauce Labs Backpack')
    page.locator('[data-test="finish"]').click()
    expect(page.locator('[data-test="complete-header"]')).to_have_text('Thank you for your order!')

def test_checkout_required_field(logged_in):
    logged_in.add_backpack()
    logged_in.open_cart()
    page = logged_in.page
    page.locator('[data-test="checkout"]').click()
    page.locator('[data-test="continue"]').click()
    expect(page.locator('[data-test="error"]')).to_contain_text('First Name is required')

def test_logout(logged_in):
    page = logged_in.page
    page.locator('#react-burger-menu-btn').click()
    page.locator('#logout_sidebar_link').click()
    expect(page.locator('[data-test="login-button"]')).to_be_visible()
