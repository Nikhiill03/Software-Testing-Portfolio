"""Print the interactive elements on a page so locators can be filled in config.py.

Usage:  python discover_locators.py [URL]
Opens Chrome (visible), waits so you can navigate (choose location, open the login form),
then dumps inputs, buttons and links to discovered_locators.json and the terminal.
"""
import json
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

URL = sys.argv[1] if len(sys.argv) > 1 else "https://www.eatsure.com"

JS = """
const out = [];
document.querySelectorAll('input, button, a, select, textarea, [role=button]').forEach(e => {
  const r = e.getBoundingClientRect();
  if (r.width === 0 || r.height === 0) return;
  out.push({
    tag: e.tagName.toLowerCase(), id: e.id || null, name: e.getAttribute('name'),
    type: e.getAttribute('type'), placeholder: e.getAttribute('placeholder'),
    maxlength: e.getAttribute('maxlength'), text: (e.innerText || '').trim().slice(0, 60),
    aria: e.getAttribute('aria-label'), css_class: (e.className || '').toString().slice(0, 80)
  });
});
return out;
"""


def main():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URL)
    print("Navigate to the page you want to inspect (e.g. open the login form).")
    input("Press Enter here when the page is ready... ")
    time.sleep(1)
    data = driver.execute_script(JS)
    with open("discovered_locators.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    for d in data:
        print(d)
    print(f"\nSaved {len(data)} elements to discovered_locators.json")
    driver.quit()


if __name__ == "__main__":
    main()
