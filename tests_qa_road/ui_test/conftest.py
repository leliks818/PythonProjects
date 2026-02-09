import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from faker import Faker

fake=Faker("ru")


@pytest.fixture
def browser(base_url):
    driver = webdriver.Chrome()
    driver.get(base_url)  # <-- сюда и «вынесли» browser.get(base_url)


    yield driver
    driver.quit()

@pytest.fixture
def base_url():
    return "https://lms.threadqa.ru/xpath-practice-hub"

@pytest.fixture
def wait_5(browser):
    return WebDriverWait(browser, 5)

@pytest.fixture
def user_name():
    return {
        "user_name_1": fake.name_nonbinary(),
        "user_name_2": "Petr Petrov",
        "placeholder" : "Введите ваше имя"
    }



@pytest.fixture(params=[
    {"email": fake.email(), "username": fake.name_male(), "password": fake.password()},
    {"email": fake.email(), "username": fake.name_female(), "password": fake.password()},
    {"email": fake.email(), "username": fake.name_nonbinary(), "password": fake.password()},
])
def user_data(request):
    return request.param





#
# @pytest.fixture
# def user_name(fake):
#     first_name = fake.name()
#     second_name = fake.name_female()
#     return {
#         "first_name": first_name,
#         "second_name": second_name,
#         "placeholder": "Введите ваше имя",
#     }

