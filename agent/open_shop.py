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

TOOL_SPECS = [
    {
        "name": "click",
        "description": "Click the element with this test_id.",
        "input_schema": {
            "type": "object",
            "properties": {
                "test_id": {
                    "type": "string",
                    "description": "The data-testid of the element to click.",
                }
            },
            "required": ["test_id"],
        },
    },
    {
        "name": "fill",
        "description": "Fill the element with this test_id.",
        "input_schema": {
            "type": "object",
            "properties": {
                "test_id": {
                    "type": "string",
                    "description": "The data-testid of the field to fill.",
                },
                "text": {
                    "type": "string",
                    "description": "The text to type.",
                },
            },
            "required": ["test_id", "text"],
        },
    },
    {
        "name": "go",
        "description": "Open this url if it stays on our shop.",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The address to open.",
                }
            },
            "required": ["url"],
        },
    },
    {
        "name": "read",
        "description": "Read the page as compact text.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "report_bug",
        "description": "Declare a bug with a short text.",
        "input_schema": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "What is wrong.",
                }
            },
            "required": ["text"],
        },
    },
    {
        "name": "listen_console",
        "description": "Return console messages from the page.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "listen_network",
        "description": "Return failed network request urls.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "finish",
        "description": "Close the browser and stop.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
]

STEPS = [
    ("go", URL),
    ("click", "link-catalog"),
    ("fill", "search-product", "mug"),
    ("click", "search-submit"),
]


open_shop()
