from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

BASE_URL_WEB = "http://localhost:3000"

@when('the lecturer accesses the "/teachers/results"')
def step_lecturer_visit_exam_result(context):
    context.driver.get(f"{BASE_URL_WEB}/teachers/results")

    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "dashboard-teachers"))
    )
    
@then('the system displays lecturer the exam results')
def step_dashboard_lecturer_exam_result_displayed(context):
    dashboard = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.ID, "dashboard-teachers"))
    )
    assert dashboard.is_displayed()
    
@then('the lecturer opens the class dropdown')
def step_open_class_dropdown(context):
    trigger = WebDriverWait(context.driver, 10).until(
       EC.element_to_be_clickable((By.CSS_SELECTOR, "#dropdown-kelas button"))
    )
    trigger.click()


@then('the lecturer selects the "{class_name}" class')
def step_select_class(context, class_name):
    print("Selecting class:", class_name)
    # XPATH harus memakai string formatting python
    xpath = f"//div[@role='option']//span[normalize-space(text())='{class_name}']"

    item = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, xpath))
    )

    context.driver.execute_script("arguments[0].click();", item)

