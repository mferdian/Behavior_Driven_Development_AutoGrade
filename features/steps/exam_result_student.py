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

@when('the student accesses the "/students/exams/history"')
def step_lecturer_visit_dashboard(context):
    context.driver.get(f"{BASE_URL_WEB}/students/exams/history")

    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div/div[2]/main/div/div/h1"))
    )
    
@then('the student sees the exam history')
def step_dashboard_lecturer_displayed(context):
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div/div[2]/main/div/div/h1"))
    )
    
@then('the student clicks an "{class_name}" exam detail')
def step_open_class_dropdown(context, class_name):
    trigger = WebDriverWait(context.driver, 10).until(
       EC.element_to_be_clickable((By.ID, f"{class_name.lower()}"))
    )
    trigger.click()


@then('the student sees the exam detail page')
def step_dashboard_lecturer_displayed(context):
    result_title = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.ID, "hasil ujian"))
    )
    result_title.is_displayed()
