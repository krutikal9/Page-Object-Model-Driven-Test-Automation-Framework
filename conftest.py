import pytest
from selenium import webdriver

@pytest.fixture(scope='module')
def driver():
    print('Fixture called')
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")

    d = webdriver.Chrome(options=options)
    d.maximize_window()

    d.implicitly_wait(10)
    yield d
    d.quit()

  

