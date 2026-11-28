from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:5001"


def go(page, url):
    if url.startswith(URL):
        return page.goto(url)
    else:
        return "invalid URL"


def click(page, test_id):
    try:
        page.get_by_test_id(test_id).click()
    except Exception as e:
        return str(e)


def fill(page, test_id, text):
    try:
        page.get_by_test_id(test_id).fill(text)
    except Exception as e:
        return str(e)


def read(page):
    return page.inner_text("body")


def listen_console(page):
    message = []
    page.on("console", lambda msg: message.append(msg.text))
    return message


def listen_network(page):
    message = []
    page.on("requestfailed", lambda req: message.append(req.url))
    return message


def report_bug(text):
    return f"BUG: {text}"


def finish(browser):
    browser.close()


def open_shop():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        logs = listen_console(page)
        network = listen_network(page)
        for step in STEPS:
            name, *arg = step
            TOOLS[name](page, *arg)
        print(read(page))
        print(logs)
        print(network)
        print(report_bug("serveur: 404"))
        input("Entrée pour fermer…")
        finish(browser)


TOOLS = {
    "go": go,
    "click": click,
    "fill": fill,
    "read": read,
    "listen_console": listen_console,
    "listen_network": listen_network,
    "report_bug": report_bug,
    "finish": finish,
}

STEPS = [
    ("go", URL),
    ("click", "link-catalog"),
    ("fill", "search-product", "mug"),
    ("click", "search-submit"),
]


open_shop()
