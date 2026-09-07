import re
from asyncio import wait_for
from pydoc import classname

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://guest:welcome2qauto@qauto2.forstudy.space/")
    page.get_by_role("button", name="Sign In").click()
    page.get_by_role("textbox", name="Email").click()
    page.get_by_role("textbox", name="Email").fill("nedzelnytskyidev+hillel02026@gmail.com")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("AYf3JtDQnAcMbnc")
    page.get_by_role("button", name="Login").click()

    page.get_by_role("button", name="Add car").click()
    page.get_by_role("spinbutton", name="Mileage").click()
    page.get_by_role("spinbutton", name="Mileage").fill("5000")
    page.get_by_role("button", name="Add").click()
    expect(page.get_by_text("Audi TTAdd fuel expenseUpdate")).to_be_visible()

    page.get_by_role("button").filter(has_text=re.compile(r"^$")).click()
    page.get_by_role("spinbutton", name="Mileage").click()
    page.get_by_role("spinbutton", name="Mileage").fill("8000")
    page.get_by_role("button", name="Save").click()
    expect(page.get_by_role("spinbutton")).to_have_value("8000");

    page.wait_for_timeout(10000)
    expect(page.get_by_role("button").filter(has_text=re.compile(r"^$"))).to_be_visible()
    page.get_by_role("button").filter(has_text=re.compile(r"^$")).click()
    expect(page.get_by_role("button", name="Remove car")).to_be_visible()
    page.get_by_role("button", name="Remove car").click()
    page.get_by_role("button", name="Remove").click()

