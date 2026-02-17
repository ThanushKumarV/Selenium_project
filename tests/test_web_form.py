from pages.web_form_page import WebFormPage
import os


def test_web_form(setup):
    driver = setup
    form = WebFormPage(driver)

    form.open_page()
    form.enter_text("Thanush Kumar Vusa")
    form.enter_password("Thanush")
    form.enter_textarea("Thanush Kumar Vusa")
    form.select_dropdown("Two")
    form.enter_datalist("Seattle")

    file_path = os.path.abspath("test_data/hasjwhka.jpg")
    form.upload_file(file_path)

    form.click_checkbox()
    form.select_today_date()
    form.move_to_readonly()
    form.pick_color("#FFFFFF")

    initial = form.move_slider()
    assert driver.find_element(*form.RANGE).get_attribute("value") != initial

    form.click_submit()

    assert form.get_title() == "Web form - target page"
