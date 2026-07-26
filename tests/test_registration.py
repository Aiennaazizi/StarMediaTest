from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from utils.test_data_reader import load_test_data


def test_registration(driver):

    #load test data from JSON file
    data = load_test_data()

    driver.get("https://www.starproperty.my/")

    login_page = LoginPage(driver)
    login_page.click_login()

    assert login_page.is_login_page_displayed()

    login_page.click_create_account()

    registration_page = RegistrationPage(driver)

    assert registration_page.is_register_button_displayed()

    registration_page.enter_name(data["name"])
    registration_page.enter_mobile(data["mobile_no"])
    registration_page.enter_email(data["email"])
    registration_page.enter_password(data["password"])
    registration_page.enter_confirm_password(data["password"])

    registration_page.set_date_of_birth(
    year=data["dob_year"],
    month_abbr=data["dob_month"],
    day=data["dob_day"]
)
    registration_page.uncheck_newsletter()
    registration_page.select_property_agent()

    registration_page.enter_agency_code(data["agency_code"])
    registration_page.enter_ren_code(data["ren_code"])

    registration_page.upload_business_card(data["business_card_path"])

    main_window = registration_page.get_current_window()

    # Open Terms
    registration_page.open_terms()

    terms_window = registration_page.get_current_window()

    assert "terms-and-condition" in registration_page.get_current_url().lower()
    assert registration_page.get_window_count() == 2

    # Return to registration
    registration_page.switch_to_window(main_window)
    assert "register" in registration_page.get_current_url().lower()

    # Open Privacy Policy
    registration_page.open_privacy_policy()
    assert "privacy" in registration_page.get_current_url().lower()
    assert registration_page.get_window_count() == 3

    registration_page.close_current_window()
    assert registration_page.get_window_count() == 2

    registration_page.switch_to_window(main_window)

    assert registration_page.is_register_button_displayed()
    assert "register" in registration_page.get_current_url().lower()
