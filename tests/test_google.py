import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

def test_google_page():
  chrome_options = ChromeOptions()
  chrome_options.browser_version = "latest"
  chrome_options.set_capability("browserName", "chrome")
  chrome_options.set_capability("selenoid:options", {"enableVNC": True, "enableVideo": False})

  driver = webdriver.Remote(
    command_executor="http://selenoid:4444/wd/hub",
    options=chrome_options
  )

  try:
    driver.get("https://www.google.com")

    title = driver.title
    print(f"Page title: {title}")
    assert title == "Google"

    time.sleep(15)

  finally:
    driver.quit()
