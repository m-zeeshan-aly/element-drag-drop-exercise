from playwright.sync_api import expect
class ControlUtils:
    
    @staticmethod
    def click_on_element(locator):
        # page = locator.page
        locator.click()
        # return page

    @staticmethod
    def get_clean_text(locator):
        """Extracts text content and applies standard professional cleaning."""
        text = locator.text_content()
        return text.strip() if text else ""

    @staticmethod
    def get_clean_attribute(locator, attribute):
        """Extracts an attribute and ensures it is a clean string."""
        attr = locator.get_attribute(attribute)
        return attr.strip() if attr else ""
    
    @staticmethod
    def validate_element_is_visible(locator):
        expect(locator).to_be_visible()

    @staticmethod
    def validate_element_have_text(locator,text):
        expect(locator).to_have_text(text)