import pytest
from utilities.driver_factory import DriverFactory
#need to find how fixures work?
@pytest.fixture()
def setup():
    driver=DriverFactory.get_driver()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    yield driver
    driver.quit()
