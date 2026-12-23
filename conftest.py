from pathlib import Path
import allure
import pytest

URL_MAP = {"Registration": "https://rahulshettyacademy.com/client/#/auth/register",
           "Login": "https://rahulshettyacademy.com/client/#/auth/login"}


def pytest_addoption(parser):
    parser.addoption("--browser_name",action="store",default="firefox",help="Browser selection")
    parser.addoption("--url_key",action="store",default="Login",choices=list(URL_MAP.keys()),help="Choose URL key")
    parser.addoption("--headless",action="store_true",default=False,help="Run browser in headless mode")
    parser.addoption("--record_video",action="store_true",default=False,help="Enable Playwright video recording")

# hook to detect failed tests
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        item.rep_call = report


@pytest.fixture(scope="session")
def browser(playwright, request):

    browser_name = request.config.getoption("browser_name")
    headless = request.config.getoption("headless")

    if browser_name == "chrome":
        browser = playwright.chromium.launch(channel="chrome",headless=headless)

    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=headless)

    elif browser_name == "chromium":
        browser = playwright.chromium.launch(headless=headless)

    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser,request):
    record_video = request.config.getoption("record_video")
    context_options = {"viewport": {"width": 1920,"height": 1080},"ignore_https_errors": False}
    if record_video:
        video_dir = Path("test-results/videos")
        video_dir.mkdir(parents=True, exist_ok=True)
        context_options["record_video_dir"] = str(video_dir)
        context_options["record_video_size"] = {"width": 640,"height": 480}
    context = browser.new_context(**context_options)
    yield context
    videos = [page.video for page in context.pages if page.video is not None]
    context.close()
    report = getattr(request.node, "rep_call", None)
    for video in videos:
        if report and report.failed:
            allure.attach.file(str(video.path()),
                               name=f"Failure Video - {request.node.name}",
                               attachment_type=allure.attachment_type.WEBM)
        else:
            video.delete()


@pytest.fixture(scope="function")
def browserInstance(context, request):
    page = context.new_page()
    url_key = request.config.getoption("url_key")
    base_url = URL_MAP.get(url_key)

    if not base_url:
        raise ValueError(f"Invalid URL key: {url_key}")

    # Start tracing for this test context
    context.tracing.start(screenshots=True,snapshots=True,sources=True)

    try:
        page.goto(base_url)
        yield page

    finally:
        # Stop tracing and save trace
        context.tracing.stop(path=f"test-results/{request.node.name}-trace.zip")
