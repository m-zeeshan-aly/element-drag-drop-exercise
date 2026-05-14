from playwright.sync_api import Page

def test_drag_and_drop(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draggableboxes/#Simple%20Drag")