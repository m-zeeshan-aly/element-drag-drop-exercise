class AcceptedElement:
    def __init__(self,page):
        self.page = page
        self._frame = page.frame_locator("//iframe[contains(@src, 'droppable/accepted-elements.html')]")
        self._header = page.locator("//li[@id ='Accepted Elements']")
        self._draggable_but_cannot_be_dropped = "//div[@id='draggable-nonvalid']"
        self._draggable = "//div[@id='draggable-nonvalid' ]/following-sibling::div[@id='draggable']"
        # self._dropable = "//div[@id='droppable' and normalize-space()='Dropped!']"
        self._accept_drop = "//div[@id='droppable']//p[contains(text(),'accept')]"
    def get_heading(self):
        return self._header
    def get_draggable_only(self):
        return self._frame.locator(self._draggable_but_cannot_be_dropped)
    
    def get_draggable(self):
        return self._frame.locator(self._draggable)
    
    def get_accept_drop(self):
        return self._frame.locator(self._accept_drop)