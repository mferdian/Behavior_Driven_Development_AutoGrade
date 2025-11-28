from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL_WEB = "http://localhost:3000"

@given('the lecturer is already authenticated')
def step_lecturer_authenticated(context):
    stored_access = context.driver.execute_script(
        "return JSON.parse(localStorage.getItem('auth-storage')).state.accessToken"
    )
    assert stored_access is not None

@when('the lecturer accesses the "/teachers/dashboard"')
def step_lecturer_visit_dashboard(context):
    context.driver.get(f"{BASE_URL_WEB}/teachers/dashboard")

    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "dashboard-teachers"))
    )

@then('the system displays lecturer the dashboard')
def step_dashboard_lecturer_displayed(context):
    dashboard = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.ID, "dashboard-teachers"))
    )
    assert dashboard.is_displayed()

@then("shows the all student’s exam results")
def step_show_exam_all_student_results(context):
    result_title = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.ID, "lecturer-exam-results-title"))
    )
    assert "ujian" in result_title.text.lower()

    exam_items = WebDriverWait(context.driver, 10).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "lecturer-exam-item"))
    )
    assert len(exam_items) > 0
