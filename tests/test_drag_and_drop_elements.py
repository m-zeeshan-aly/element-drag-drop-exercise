from playwright.sync_api import Page,expect
from pages.acceptedElmentsPage import AcceptedElement
from utils.controlUtils import ControlUtils

def test_only_draggable(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    accept_p = AcceptedElement(page)

    expect(accept_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(accept_p.get_heading())
    expect(accept_p.get_heading()).to_have_class("resp-tab-item resp-tab-active")

    accept_p.get_draggable_only().drag_to(accept_p.get_accept_drop())


    page.wait_for_timeout(2000)