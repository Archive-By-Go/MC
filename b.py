import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager

# ---------------- بيانات تسجيل الدخول ----------------
USERNAME = "JADGO1220"
PASSWORD = "123123123"

# ---------------- إعداد المتصفح ----------------
options = Options()
options.headless = False  # ضع True إذا تريد الخلفية، False للتأكد من الضغط
service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service, options=options)
wait = WebDriverWait(driver, 15)

# ---------------- تسجيل الدخول ----------------
driver.get("https://www.mcserverhost.com/login")
wait.until(EC.presence_of_element_located((By.ID, "auth-username"))).send_keys(USERNAME)
wait.until(EC.presence_of_element_located((By.ID, "auth-password"))).send_keys(PASSWORD)
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]"))).click()

# انتظر قليلاً حتى يتم تسجيل الدخول
time.sleep(5)

# ---------------- الدخول مباشرة للوحة السيرفر ----------------
driver.get("https://www.mcserverhost.com/servers/7d199980/dashboard")
time.sleep(5)

# ---------------- الضغط على زر RENEW كل دقيقة ----------------
while True:
    try:
        # البحث عن زر RENEW
        renew_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.billing-button.renew.pseudo")))
        renew_button.click()
        print("✅ تم الضغط على زر RENEW")
    except Exception as e:
        print("❌ لم يتم العثور على الزر، أو حدث خطأ:", e)

    # الانتظار دقيقة قبل المحاولة التالية
    time.sleep(60)
