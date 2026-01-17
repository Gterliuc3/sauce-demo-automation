import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

@pytest.mark.order(3)
def test_inventory_count(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    assert inventory_page.get_items_count() > 0


@pytest.mark.order(4)
def test_add_remove_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")


@pytest.mark.order(5)
def test_checkout_flow(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(logged_in_driver)
    checkout_page.fill_info("John", "Doe", "12345")
    checkout_page.finish_checkout()

    assert checkout_page.is_complete()
