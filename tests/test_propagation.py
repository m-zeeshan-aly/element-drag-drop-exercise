from playwright.sync_api import Page,expect
from pages.propogationPage import Propogation
from utils.controlUtils import ControlUtils
def test_drop_on_outer_droppable_inner_not_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_outer_droppable_inner_not_greedy(text= "Inner droppable (not greedy)")
    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_not_greedy(text= "Inner droppable (not greedy)")).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_not_greedy_inner(text= "Inner droppable (not greedy)")).to_have_css("background-color", "rgb(233, 233, 233)")
    page.wait_for_timeout(2000)
    

def test_drop_on_inner_droppable_inner_not_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_not_greedy_inner(text= "Inner droppable (not greedy)")
    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_not_greedy(text="Dropped!")).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_not_greedy_inner(text="Dropped!")).to_have_css("background-color", "rgb(255, 250, 144)")
    page.wait_for_timeout(2000)

    

def test_drop_on_outer_droppable_inner_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_outer_droppable_inner_greedy(text= "Inner droppable (greedy)")
    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_greedy(text= "Inner droppable (greedy)")).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_greedy_inner(text= "Inner droppable (greedy)")).to_have_css("background-color", "rgb(233, 233, 233)")
    page.wait_for_timeout(2000)
    

def test_drop_on_outer_droppable_inner_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_greedy_inner(text= "Inner droppable (greedy)")
    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_greedy(text= "Dropped!")).to_have_css("background-color", "rgb(233, 233, 233)")
    expect(prop_p.get_greedy_inner(text= "Dropped!")).to_have_css("background-color", "rgb(255, 250, 144)")
    page.wait_for_timeout(2000)




# #################################################################


def test_drop_on_outer_droppable_inner_not_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_outer_droppable_inner_not_greedy_1()

    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_not_greedy_1()).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_not_greedy_inner_1()).to_have_css("background-color", "rgb(233, 233, 233)")
    page.wait_for_timeout(2000)




def test_drop_on_inner_droppable_inner_not_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_not_greedy_inner_1()
    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_not_greedy_1()).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_not_greedy_inner_1()).to_have_css("background-color", "rgb(255, 250, 144)")
    page.wait_for_timeout(2000)





def test_drop_on_outer_droppable_inner_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_outer_droppable_inner_greedy_1()
    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_greedy_1()).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_greedy_inner_1()).to_have_css("background-color", "rgb(233, 233, 233)")
    page.wait_for_timeout(2000)
    

def test_drop_on_outer_droppable_inner_gready(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_greedy_inner_1()
    source.drag_to(destination)
    expect(prop_p.get_outer_droppable_inner_greedy_1()).to_have_css("background-color", "rgb(233, 233, 233)")
    expect(prop_p.get_greedy_inner_1()).to_have_css("background-color", "rgb(255, 250, 144)")
    page.wait_for_timeout(2000)




# #################################################################


def test_drop_on_outer_droppable_inner_not_gready_and_conditional(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_outer_droppable_inner_not_greedy_1()

    expect(destination).to_have_css("background-color", "rgb(233, 233, 233)")

    # Get bounding boxes for mouse targeting
    src_box = source.bounding_box()
    dest_box = destination.bounding_box()

    # --- PHASE 2: DURING DRAG (The Blue State) ---
    # 1. Move mouse to center of source element
    page.mouse.move(src_box["x"] + src_box["width"] / 2, src_box["y"] + src_box["height"] / 2)
    # 2. Click and hold down
    page.mouse.down()
    
    # 3. Move mouse to center of destination box (Holding the element)
    page.mouse.move(dest_box["x"] + dest_box["width"] / 2, dest_box["y"] + dest_box["height"] / 2)

    # 4. ASSERT THE BLUE COLOR HERE (While mouse is still down!)
    # Note: Replace 'rgb(x, y, z)' with the exact blue RGB value your browser uses
    expect(destination).to_have_css("background-color", "rgb(0, 127, 255)") 

    # --- PHASE 3: AFTER DROP ---
    # 5. Finally release the mouse to drop it
    page.mouse.up()

    expect(prop_p.get_outer_droppable_inner_not_greedy_1()).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_not_greedy_inner_1()).to_have_css("background-color", "rgb(233, 233, 233)")

    page.wait_for_timeout(2000)





def test_drop_on_inner_droppable_inner_not_gready_and_conditional(page:Page):
    page.goto(url="https://www.globalsqa.com/demo-site/draganddrop/")
    prop_p = Propogation(page)
    expect(prop_p.get_heading()).to_be_visible()
    ControlUtils.click_on_element(prop_p.get_heading())

    source = prop_p.get_source()
    destination = prop_p.get_not_greedy_inner_1()

    expect(destination).to_have_css("background-color", "rgb(233, 233, 233)")

    # Get bounding boxes for mouse targeting
    src_box = source.bounding_box()
    dest_box = destination.bounding_box()

    # --- PHASE 2: DURING DRAG (The Blue State) ---
    # 1. Move mouse to center of source element
    page.mouse.move(src_box["x"] + src_box["width"] / 2, src_box["y"] + src_box["height"] / 2)
    # 2. Click and hold down
    page.mouse.down()
    
    # 3. Move mouse to center of destination box (Holding the element)
    page.mouse.move(dest_box["x"] + dest_box["width"] / 2, dest_box["y"] + dest_box["height"] / 2)

    # 4. ASSERT THE BLUE COLOR HERE (While mouse is still down!)
    # Note: Replace 'rgb(x, y, z)' with the exact blue RGB value your browser uses
    expect(destination).to_have_css("background-color", "rgb(0, 127, 255)") 

    # --- PHASE 3: AFTER DROP ---
    # 5. Finally release the mouse to drop it
    page.mouse.up()

    expect(prop_p.get_outer_droppable_inner_not_greedy_1()).to_have_css("background-color", "rgb(255, 250, 144)")
    expect(prop_p.get_not_greedy_inner_1()).to_have_css("background-color", "rgb(255, 250, 144)")

    page.wait_for_timeout(2000)



    