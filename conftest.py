import pytest
import yaml
from utils.driver_factory import get_driver

@pytest.fixture(scope="session")
def config():
    with open("config/config.yaml") as f:
        return yaml.safe_load(f)

@pytest.fixture
def driver(config):
    driver = get_driver(config["browser"])
    driver.get(config["base_url"])
    yield driver
    driver.quit()
