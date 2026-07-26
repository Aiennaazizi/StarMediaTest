from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.search_page import SearchPage
from utils.test_data_reader import load_test_data
from pages.property_listing_page import PropertyListingPage
from pages.compare_page import ComparePage
from pages.bookmark_page import BookmarkPage
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def test_enquiry_bookmark(driver):
    data = load_test_data()

    driver.get("https://www.starproperty.my/")

    login_page = LoginPage(driver)
    login_page.click_login()
    assert login_page.is_login_page_displayed()

    login_page.login(data["general_user_email"], data["general_user_password"])

    driver.get("https://www.starproperty.my/")
    assert driver.current_url.rstrip("/") == "https://www.starproperty.my"

    search_page = SearchPage(driver)
    search_page.search_to_buy(data["search_keyword"])

    assert "to-buy/search" in driver.current_url
    assert "kuala" in driver.current_url.lower()

    # Capture price/location of first 2 properties
    listing_page = PropertyListingPage(driver)

    prop1_price = listing_page.get_property_price(1)
    prop1_location = listing_page.get_property_location(1)
    prop1_id = listing_page.get_property_id(1)

    prop2_price = listing_page.get_property_price(2)
    prop2_location = listing_page.get_property_location(2)
    prop2_id = listing_page.get_property_id(2)

    logger.info(f"Property 1: {prop1_price}, {prop1_location}")
    logger.info(f"Property 2: {prop2_price}, {prop2_location}")

    # Bookmark the same 2 properties
    listing_page.click_bookmark_by_index(1)
    listing_page.click_bookmark_by_index(2)

# Open bookmark panel, then verify
    bookmark_page = BookmarkPage(driver)
    bookmark_page.open_bookmarked_section()
    bookmark_page.wait_for_bookmarked_count(2) 
    assert bookmark_page.get_bookmarked_count() == 2

    bookmark_page.select_bookmark(0)
    bookmark_page.select_bookmark(1)
    bookmark_page.click_compare()

    assert "compare_bookmark" in driver.current_url.lower()

    compare_page = ComparePage(driver)
    compare_page.click_send_enquiry(prop2_id)      
    assert compare_page.is_enquiry_form_displayed()  

    compare_page.fill_enquiry_form(
        name=data["enquiry_name"],
        phone=data["enquiry_phone"],
        email=data["enquiry_email"]
    )
    compare_page.close_enquiry_form()

    # Go to dashboard, then logout
    login_page.go_to_dashboard()
    login_page.logout()

    assert driver.current_url.rstrip("/") == "https://www.starproperty.my"
