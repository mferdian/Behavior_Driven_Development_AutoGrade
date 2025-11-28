from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL_WEB = "http://localhost:3000"

@given('the student is already authenticated')
def step_student_authenticated(context):
    stored_access = context.driver.execute_script(
        "return JSON.parse(localStorage.getItem('auth-storage')).state.accessToken"
    )
    assert stored_access is not None
    
@when('the student accesses the "/students/dashboard"')
def step_student_visit_dashboard(context):
    context.driver.get(f"{BASE_URL_WEB}/students/dashboard")
    
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "dashboard-students"))
    )

@then('the system displays student the dashboard')
def step_dashboard_student_displayed(context):
    dashboard = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.ID, "dashboard-students"))
    )
    assert dashboard.is_displayed()


@then("shows the student’s exam results")
def step_show_exam_results(context):
    result_title = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.ID, "student-exam-results-title"))
    )
    assert "hasil ujian" in result_title.text.lower()
    exam_items = WebDriverWait(context.driver, 10).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "student-exam-item"))
    )
    assert len(exam_items) > 0
