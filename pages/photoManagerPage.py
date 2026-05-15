from dataclasses import dataclass
@dataclass
class Itemsnapshot:
    index :int
    heading: str
    image_scr:str
    zoom:str
    delete:str

class PhotoManager:
    def __init__(self,page):
        self.page = page
        self._header = page.locator("//li[@id ='Photo Manager']")
        self._frame = page.frame_locator("//iframe[contains(@src, 'photo-manager.html')]")
        self._galary_items = "//ul[@id='gallery']//li"  # gives you the all items in the section
        self._photo_gallery = "//ul[@id='gallery']"

        self._item_heading = "//h5"
        self._item_image = "//img"
        self._item_zoom_icon = "//a[@title='View larger image']"
        self._item_delete_icon = "//a[@title='Delete this image']"

        self._zoom_item_heading = "//div[contains(@class, 'ui-dialog') and contains(@style, 'display: block')]//span[@class='ui-dialog-title']"
        self._zoom_item_close_button = "//div[contains(@class, 'ui-dialog') and contains(@style, 'display: block')]//button"
        self._zoom_item_image = "//div[contains(@class, 'ui-dialog') and contains(@style, 'display: block')]//img"

        self._trash_heading = "//div[@id='trash']//h4"
        self._trash_items = "//div[@id='trash']//ul//li"
        self.trash_box = "//div[@id='trash']"

        self._move_back_button = "//a[@title='Recycle this image']"



    @property
    def get_zoom_in_heading(self):
        return self._frame.locator(self._zoom_item_heading)
        # return self._zoom_item_heading
    
    @property
    def get_zoom_in_close_button(self):
        return self._frame.locator(self._zoom_item_close_button)
        # return self._zoom_item_close_button
    
    @property
    def get_zoom_in_image(self):
        return self._frame.locator(self._zoom_item_image)
        # return self._zoom_item_image

    @property
    def get_trash_box(self):
        return self._frame.locator(self.trash_box )

    @property
    def get_photo_gallery(self):
        return self._frame.locator(self._photo_gallery)

    def get_all_items(self):
        return self._frame.locator(self._galary_items)
    
    def get_all_trash_items(self):
        return self._frame.locator(self._trash_items)
    
    def get_item_heading(self,item):
        return item.locator(self._item_heading)
    
    def get_item_image(self,item):
        return item.locator(self._item_image)
    
    def get_item_zoom_icon(self,item):
        return item.locator(self._item_zoom_icon)
    
    def get_item_delete_icon(self,item):
        return item.locator(self._item_delete_icon)
    
    def snapshot(self,index, heading,image_src,zoom,delete):
        return Itemsnapshot(
            index=index,
            heading=heading,
            image_scr=image_src,
            zoom=zoom,
            delete=delete
        )
    
    def get_trash_item_image(self,item):
        return item.locator(self._item_image)
    
    def get_trash_item_move_back_button(self,item):
        return item.locator(self._move_back_button)
    
    def get_trash_item_zoom_icon(self,item):
        return item.locator(self._item_zoom_icon)
