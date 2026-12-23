from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(locale='pl-PL')
    page.on('pageerror',lambda error:print(error))
    for w,h in [(1440,960),(390,844),(1024,768),(320,680)]:
        page.set_viewport_size(dict(width=w,height=h))
        page.goto("about:blank")
        page.set_content((root/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+(root/'style.css').read_text()+'</style>').replace('<script src="demo.js"></script>','<script>'+(root/'demo.js').read_text()+'</script>'))
        page.wait_for_selector('#plot svg')
        assert page.evaluate("document.body.scrollWidth") == w
        print(w,page.evaluate('[document.body.scrollWidth,document.body.scrollHeight]'))
        if w in (1440,390):
            page.screenshot(path=root/f'{w}.png',full_page=True)
        page.locator('.cite').last.click()
        if w==1440: page.screenshot(path=root/'source.png')
        page.keyboard.press('Escape')
        page.locator('#plot button').last.click()
        assert page.locator('dialog').is_visible()
    browser.close()
