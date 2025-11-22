from selenium import webdriver
import pytest
import os
import pytest_html
import requests

from utils.data_loader import config_file_yml


@pytest.fixture(scope="session")
def base_api_url():
    result = config_file_yml()
    return result["base_api_url"], result["headers"]


@pytest.fixture(scope="session")
def base_url():
    result = config_file_yml()
    return result["base_url"]


@pytest.fixture(scope="class")
def setup(request, base_url):
    browser = request.config.getoption("--browser")
    browser.lower()
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge()
    else:
        raise ValueError("Incorrect Browser, Mention Valid Browser")

    driver.maximize_window()
    driver.get(base_url)
    request.cls.driver = driver
    request.cls.base_url = base_url

    for item in request.session.items:
        if item.nodeid.startswith(request.node.nodeid):
            item._driver = driver

    yield
    driver.quit()


@pytest.fixture(scope="session")
def setup_api(base_api_url):
    api_url, headers = base_api_url
    session = requests.Session()
    session.headers.update(headers)
    yield session, api_url
    print("Done")


def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome", help="Type of browser. e.g. chrome or firefox or edge"
    )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])
    if report.when == "call":
        # always add url to report
        extra.append(pytest_html.extras.url("https://automationexercise.com/"))
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            # only add additional html on failure
            html_path = getattr(item.config.option, "htmlpath", None)
            if html_path:
                report_directory = os.path.dirname(html_path)
                file_name = report.nodeid.replace("::", "_") + ".png"
                destination_file = os.path.join(report_directory, file_name)
                driver = getattr(item, "_driver", None)
                driver.save_screenshot(destination_file)
                if file_name:
                    html = '<div><img src="%s" alt="screenshot" style="width:300px;height:200px" '\
                           'onclick="window.open(this.src)" align="right"/></div>' % file_name
                    extra.append(pytest_html.extras.html(html))
        report.extra = extra


def pytest_html_report_title(report):
    report.title = "Test Automation Framework Report"