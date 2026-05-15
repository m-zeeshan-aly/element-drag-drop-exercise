from playwright.sync_api import Page
from pages.photoManagerPage import PhotoManager, Itemsnapshot
import random
from utils.controlUtils import ControlUtils

def test_zoom_in_and_zoom_out_test(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    pm_p = PhotoManager(page)
    items = pm_p.get_all_items()
    # lets chose a random item form the list and we will do test on the selected item
    index = random.randrange(items.count())
    selected_item = items.nth(index)

    print("selected item index : ",index)
    print("Item heaind : ",ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item)))
    print("Item  Image: ",ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src"))
    print("Item zoom : ",ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item)))
    print("Item delete : ",ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item)))

    heading = ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item))
    image_src = ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src")
    zoom = ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item))
    delete = ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item))

    ControlUtils.validate_element_have_text(pm_p.get_item_zoom_icon(selected_item),"View larger")
    ControlUtils.validate_element_have_text(pm_p.get_item_delete_icon(selected_item),"Delete image")
    
    snapshot = pm_p.snapshot(index,heading,image_src,zoom,delete)

    ControlUtils.click_on_element(pm_p.get_item_zoom_icon(selected_item))

    ControlUtils.validate_element_is_visible(pm_p.get_zoom_in_heading)

    print("Zoom in item heading      : ",ControlUtils.get_clean_text(pm_p.get_zoom_in_heading))
    print("Zoom in item image        : ",ControlUtils.get_clean_attribute(pm_p.get_zoom_in_image,"src"))
    print("Zoom in item close button : ",ControlUtils.get_clean_text(pm_p.get_zoom_in_close_button))
    page.wait_for_timeout(3000)

    heading = ControlUtils.get_clean_text(pm_p.get_zoom_in_heading)
    image_src = ControlUtils.get_clean_attribute(pm_p.get_zoom_in_image,"src")
    zoom = ControlUtils.get_clean_text(pm_p.get_zoom_in_close_button)

    snapshot_after_zoom = pm_p.snapshot(index,heading,image_src,zoom,"")

    ControlUtils.validate_element_is_visible(pm_p.get_zoom_in_close_button)
    ControlUtils.click_on_element(pm_p.get_zoom_in_close_button)
    page.wait_for_timeout(3000)

    assert snapshot.image_scr.replace("_min", "") == snapshot_after_zoom.image_scr, "Image missmach"





def test_item_removed_after_moving_to_trash(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    pm_p = PhotoManager(page)
    items = pm_p.get_all_items()
    # lets chose a random item form the list and we will do test on the selected item
    index = random.randrange(items.count())
    selected_item = items.nth(index)
    count_before_drag_to_trash = items.count()

    print("selected item index : ",index)
    print("Item heaind : ",ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item)))
    print("Item  Image: ",ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src"))
    print("Item zoom : ",ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item)))
    print("Item delete : ",ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item)))

    heading = ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item))
    image_src = ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src")
    zoom = ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item))
    delete = ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item))

    ControlUtils.validate_element_have_text(pm_p.get_item_zoom_icon(selected_item),"View larger")
    ControlUtils.validate_element_have_text(pm_p.get_item_delete_icon(selected_item),"Delete image")
    
    snapshot = pm_p.snapshot(index,heading,image_src,zoom,delete)

    selected_item.drag_to(pm_p.get_trash_box)
    page.wait_for_timeout(2000)
    items = pm_p.get_all_items()
    count_after_drag_to_trash = items.count()

    print("count_after_drag_to_trash : ",count_after_drag_to_trash  )
    print("count_befroe_drag_to_trash : ",count_before_drag_to_trash )

    assert count_after_drag_to_trash < count_before_drag_to_trash , "Items in the list are f{count_after_drag_to_trash} < f{count_before_drag_to_trash} "

    for i in range(items.count()):
        item = items.nth(i)
        image_src = ControlUtils.get_clean_attribute(pm_p.get_item_image(item),"src")
        if image_src == snapshot.image_scr:
            print("Item is not moved to trash")
        










def test_item_count_in_trash_quals_to_moved_items(page:Page,n=2):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    pm_p = PhotoManager(page)
    items = pm_p.get_all_items()
    count_before_drag_to_trash = items.count()

    snapshot_list = [] 

    for i in range(n):
        items = pm_p.get_all_items()
        # lets chose a random item form the list and we will do test on the selected item
        index = random.randrange(items.count())
        selected_item = items.nth(index)

        print("selected item index : ",index)
        print("Item heaind : ",ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item)))
        print("Item  Image: ",ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src"))
        print("Item zoom : ",ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item)))
        print("Item delete : ",ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item)))

        heading = ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item))
        image_src = ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src")
        zoom = ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item))
        delete = ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item))

        ControlUtils.validate_element_have_text(pm_p.get_item_zoom_icon(selected_item),"View larger")
        ControlUtils.validate_element_have_text(pm_p.get_item_delete_icon(selected_item),"Delete image")
        
        snapshot = pm_p.snapshot(index,heading,image_src,zoom,delete)
        snapshot_list.append(snapshot)

        selected_item.drag_to(pm_p.get_trash_box)
        page.wait_for_timeout(2000)


    items = pm_p.get_all_items()
    count_after_drag_to_trash = items.count()

    print("count_after_drag_to_trash : ",count_after_drag_to_trash  )
    print("count_befroe_drag_to_trash : ",count_before_drag_to_trash )

    assert count_after_drag_to_trash < count_before_drag_to_trash , "Items in the list are f{count_after_drag_to_trash} < f{count_before_drag_to_trash} "

    trash_items = pm_p.get_all_trash_items()
    count_of_trash_items = trash_items.count()

    print("items count in trash : ", count_of_trash_items )

    assert count_after_drag_to_trash + count_of_trash_items == count_before_drag_to_trash, "Items count missmatch"







def test_verify_item_idenetity_in_trash(page:Page,n=2):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    pm_p = PhotoManager(page)
    items = pm_p.get_all_items()
    count_before_drag_to_trash = items.count()

    snapshot_list: Itemsnapshot = [] 

    for i in range(n):
        items = pm_p.get_all_items()
        # lets chose a random item form the list and we will do test on the selected item
        index = random.randrange(items.count())
        selected_item = items.nth(index)

        print("selected item index : ",index)
        print("Item heaind : ",ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item)))
        print("Item  Image: ",ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src"))
        print("Item zoom : ",ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item)))
        print("Item delete : ",ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item)))

        heading = ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item))
        image_src = ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src")
        zoom = ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item))
        delete = ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item))

        ControlUtils.validate_element_have_text(pm_p.get_item_zoom_icon(selected_item),"View larger")
        ControlUtils.validate_element_have_text(pm_p.get_item_delete_icon(selected_item),"Delete image")
        
        snapshot = pm_p.snapshot(index,heading,image_src,zoom,delete)
        snapshot_list.append(snapshot)

        selected_item.drag_to(pm_p.get_trash_box)
        page.wait_for_timeout(2000)


    items = pm_p.get_all_items()
    count_after_drag_to_trash = items.count()

    print("count_after_drag_to_trash : ",count_after_drag_to_trash  )
    print("count_befroe_drag_to_trash : ",count_before_drag_to_trash )

    assert count_after_drag_to_trash < count_before_drag_to_trash , "Items in the list are f{count_after_drag_to_trash} < f{count_before_drag_to_trash} "

    trash_items = pm_p.get_all_trash_items()
    count_of_trash_items = trash_items.count()

    print("items count in trash : ", count_of_trash_items )

    assert count_after_drag_to_trash + count_of_trash_items == count_before_drag_to_trash, "Items count missmatch"


    for i in range(count_of_trash_items):
        trash_item = trash_items.nth(i)
        image_src = ControlUtils.get_clean_attribute(pm_p.get_trash_item_image(trash_item),"src")
        print(image_src)
        for snapshot in snapshot_list:
            if snapshot.image_scr == image_src:
                print("image found in the trash")
                break

        
        

















def test_verify_items_count_after_getting_items_back_from_trash_using_button(page:Page,n=2):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    pm_p = PhotoManager(page)
    items = pm_p.get_all_items()
    count_before_drag_to_trash = items.count()

    snapshot_list: Itemsnapshot = [] 

    for i in range(n):
        items = pm_p.get_all_items()
        # lets chose a random item form the list and we will do test on the selected item
        index = random.randrange(items.count())
        selected_item = items.nth(index)

        print("selected item index : ",index)
        print("Item heaind : ",ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item)))
        print("Item  Image: ",ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src"))
        print("Item zoom : ",ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item)))
        print("Item delete : ",ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item)))

        heading = ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item))
        image_src = ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src")
        zoom = ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item))
        delete = ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item))

        ControlUtils.validate_element_have_text(pm_p.get_item_zoom_icon(selected_item),"View larger")
        ControlUtils.validate_element_have_text(pm_p.get_item_delete_icon(selected_item),"Delete image")
        
        snapshot = pm_p.snapshot(index,heading,image_src,zoom,delete)
        snapshot_list.append(snapshot)

        selected_item.drag_to(pm_p.get_trash_box)
        page.wait_for_timeout(2000)


    items = pm_p.get_all_items()
    count_after_drag_to_trash = items.count()

    print("count_after_drag_to_trash : ",count_after_drag_to_trash  )
    print("count_befroe_drag_to_trash : ",count_before_drag_to_trash )

    assert count_after_drag_to_trash < count_before_drag_to_trash , "Items in the list are f{count_after_drag_to_trash} < f{count_before_drag_to_trash} "

    trash_items = pm_p.get_all_trash_items()
    count_of_trash_items = trash_items.count()

    print("items count in trash : ", count_of_trash_items )

    assert count_after_drag_to_trash + count_of_trash_items == count_before_drag_to_trash, "Items count missmatch"


    for i in range(count_of_trash_items):
        trash_item = trash_items.nth(0)
        ControlUtils.click_on_element(pm_p.get_trash_item_move_back_button(trash_item))
        page.wait_for_timeout(2000)

    
    trash_items = pm_p.get_all_trash_items()
    count_of_trash_items = trash_items.count()
    assert count_of_trash_items == 0, "Items are in the trash"

    items = pm_p.get_all_items()
    count_after_drag_to_trash = items.count()

    assert count_after_drag_to_trash == count_before_drag_to_trash , "Item count missmatch after getting items form the trash"

        












def test_verify_items_count_after_getting_items_back_from_trash_using_drag_and_drop(page:Page,n=2):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    pm_p = PhotoManager(page)
    items = pm_p.get_all_items()
    count_before_drag_to_trash = items.count()

    snapshot_list: Itemsnapshot = [] 

    for i in range(n):
        items = pm_p.get_all_items()
        # lets chose a random item form the list and we will do test on the selected item
        index = random.randrange(items.count())
        selected_item = items.nth(index)

        print("selected item index : ",index)
        print("Item heaind : ",ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item)))
        print("Item  Image: ",ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src"))
        print("Item zoom : ",ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item)))
        print("Item delete : ",ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item)))

        heading = ControlUtils.get_clean_text(pm_p.get_item_heading(selected_item))
        image_src = ControlUtils.get_clean_attribute(pm_p.get_item_image(selected_item),"src")
        zoom = ControlUtils.get_clean_text(pm_p.get_item_zoom_icon(selected_item))
        delete = ControlUtils.get_clean_text(pm_p.get_item_delete_icon(selected_item))

        ControlUtils.validate_element_have_text(pm_p.get_item_zoom_icon(selected_item),"View larger")
        ControlUtils.validate_element_have_text(pm_p.get_item_delete_icon(selected_item),"Delete image")
        
        snapshot = pm_p.snapshot(index,heading,image_src,zoom,delete)
        snapshot_list.append(snapshot)

        selected_item.drag_to(pm_p.get_trash_box)
        page.wait_for_timeout(2000)


    items = pm_p.get_all_items()
    count_after_drag_to_trash = items.count()

    print("count_after_drag_to_trash : ",count_after_drag_to_trash  )
    print("count_befroe_drag_to_trash : ",count_before_drag_to_trash )

    assert count_after_drag_to_trash < count_before_drag_to_trash , "Items in the list are f{count_after_drag_to_trash} < f{count_before_drag_to_trash} "

    trash_items = pm_p.get_all_trash_items()
    count_of_trash_items = trash_items.count()

    print("items count in trash : ", count_of_trash_items )

    assert count_after_drag_to_trash + count_of_trash_items == count_before_drag_to_trash, "Items count missmatch"


    for i in range(count_of_trash_items):
        trash_item = trash_items.nth(0)
        trash_item.drag_to(pm_p.get_photo_gallery)
        # ControlUtils.click_on_element(pm_p.get_trash_item_move_back_button(trash_item))
        page.wait_for_timeout(2000)

    
    trash_items = pm_p.get_all_trash_items()
    count_of_trash_items = trash_items.count()
    assert count_of_trash_items == 0, "Items are in the trash"

    items = pm_p.get_all_items()
    count_after_drag_to_trash = items.count()

    assert count_after_drag_to_trash == count_before_drag_to_trash , "Item count missmatch after getting items form the trash"

        
        

