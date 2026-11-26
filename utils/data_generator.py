"""Pytest fixtures for browser setup and user authentication"""

import logging
import pytest
from selenium import webdriver

from models.user import User
from pages.login_page import LoginPage
from utils.logger_config import configure_logger

BASE_URL = "https://icarro-v1.netlify.app/"

DEFAULT_USER = User(
    first_name="Test",
    last_name="User",
    email="qa_icarro_user@gmail.com",
    password="TestPass!12345",
)

configure_logger()
logger = logging.getLogger(__name__)


@pytest.fixture
def driver(request):
    """Initializes Chrome WebDriver before a test and closes it afterward"""
    logger.info("=== Start test: %s ===", request.node.name)
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get(BASE_URL)

    yield browser

    logger.info("=== End test: %s ===\n", request.node.name)
    browser.quit()


@pytest.fixture
def authenticated(driver):
    """Logs in as the default test user and returns the authenticated driver"""
    logger.debug("Running 'authenticated' fixture setup")
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_login_form(DEFAULT_USER)
    login_page.click_on_login_button()
    if login_page.is_visible(login_page.MODAL_OK_BUTTON, timeout=15):
        login_page.close_modal()

    assert login_page.is_sign_out_displayed(timeout=15), "Failed to log in inside 'authenticated' fixture"

    return driver

"""Test data generation helpers using Faker and UUID"""

import random
import uuid
from faker import Faker

from conftest import DEFAULT_USER
from models.car import Car
from models.user import User

fake = Faker()


def generate_unique_email() -> str:
    """Generates a unique email address for registration and negative login tests"""
    return f"qa_icarro_{uuid.uuid4().hex[:8]}@gmail.com"


def generate_user() -> User:
    """Creates a new valid User with a unique email"""
    return User(
        first_name=fake.first_name(),
        last_name=fake.last_name(),
        email=generate_unique_email(),
        password=DEFAULT_USER.password,
    )


def generate_car() -> Car:
    """Creates a Car object with valid random test data"""
    return Car(
        city="Haifa",
        manufacture="Toyota",
        model="Corolla",
        year=str(random.randint(2015, 2024)),
        fuel="Petrol",
        gear="Automatic",
        wheels_drive="FWD",
        doors="4",
        seats="5",
        car_class="Comfort",
        serial_number=f"IL-{uuid.uuid4().hex[:6].upper()}",
        price_per_day=str(random.randint(50, 150)),
        about=fake.sentence(nb_words=4),
    )