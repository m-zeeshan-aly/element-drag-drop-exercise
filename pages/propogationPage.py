class Propogation:
    def __init__(self,page):
        self.page = page
        self._frame = page.frame_locator("//iframe[contains(@src, 'droppable/propagation.html')]")
        self._header = page.locator("//li[@id ='Propagation']")
        self._drag_me = "//p[normalize-space()='Drag me to my target']/parent::div[@id='draggable']"
        self._outer_drapable_inner_not_greedy = "//p[normalize-space()='{text}']/parent::div[@id='droppable-inner']/parent::div[@id='droppable']"
        self._outer_drapable_inner_greedy = "//p[normalize-space()='{text}']/parent::div[@id='droppable2-inner']/parent::div[@id='droppable2']"
        self._inner_greedy = "//p[normalize-space()='{text}']/parent::div[@id='droppable2-inner']"
        self._inner_not_greedy = "//p[normalize-space()='{text}']/parent::div[@id='droppable-inner']"


        self._inner_greedy_1 = "//div[@id='droppable2-inner']"
        self._outer_drapable_inner_greedy_1 = "//div[@id='droppable2-inner']/parent::div[@id='droppable2']"
        self._inner_not_greedy_1 = "//div[@id='droppable-inner']"
        self._outer_drapable_inner_not_greedy_1 = "//div[@id='droppable-inner']/parent::div[@id='droppable']"



        self._outer_not_greedy_inner_bool = False

    def get_heading(self):
        return self._header
    
    def set_outer_droppable_inner_not_greedy_to_ture(self,val_boolean):
        self._outer_not_greedy_inner_bool = val_boolean

    def get_outer_droppable_inner_not_greedy_bool_value(self):
        return self._outer_not_greedy_inner_bool
    
    def get_source(self):
        return self._frame.locator(self._drag_me)
    
    
    def get_greedy_inner_1(self):
        return self._frame.locator(self._inner_greedy_1)
    
    def get_outer_droppable_inner_greedy_1(self):
        return self._frame.locator(self._outer_drapable_inner_greedy_1)
    
    def get_not_greedy_inner_1(self):
        return self._frame.locator(self._inner_not_greedy_1)
    
    def get_outer_droppable_inner_not_greedy_1(self):
        return self._frame.locator(self._outer_drapable_inner_not_greedy_1)
    


    #############################

    def get_greedy_inner(self,text):
        return self._frame.locator(self._inner_greedy.format(text=text))
    
    def get_not_greedy_inner(self,text):
        return self._frame.locator(self._inner_not_greedy.format(text=text))
    
    def get_outer_droppable_inner_greedy(self,text):
        return self._frame.locator(self._outer_drapable_inner_greedy.format(text=text))
    
    def get_outer_droppable_inner_not_greedy(self,text):
        return self._frame.locator(self._outer_drapable_inner_not_greedy.format(text=text))