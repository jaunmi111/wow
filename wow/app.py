from flask import Flask, request, render_template
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    price = None
    item_name = None
    if request.method == "POST":
        item_name = request.form.get("item")
        options = Options()
        options.headless = True
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        
        url = f"https://undermine.exchange/#eu-uldum/search/{item_name.replace(' ', '%20')}"
        driver.get(url)
        
        try:
            wait = WebDriverWait(driver, 20)
            price_element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".market-price")))
            price = price_element.text
        except:
            price = "No se pudo obtener el precio."
        finally:
            driver.quit()
    
    return render_template("index.html", price=price, item_name=item_name)

if __name__ == "__main__":
    app.run(debug=True)
