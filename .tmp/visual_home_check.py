from pathlib import Path
import json
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options as EdgeOptions

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".tmp" / "screens"
OUT.mkdir(parents=True, exist_ok=True)

options = EdgeOptions()
options.binary_location = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
options.add_argument("--headless=new")
options.add_argument("--window-size=1440,2200")
options.add_argument("--force-device-scale-factor=1")
options.add_argument("--hide-scrollbars")
options.add_argument("--autoplay-policy=no-user-gesture-required")

results = {}
driver = webdriver.Edge(options=options)
try:
    driver.get("http://127.0.0.1:8000/index.html")
    time.sleep(1.0)
    results["title"] = driver.title
    driver.save_screenshot(str(OUT / "home_closed.png"))

    overlay = driver.find_element(By.ID, "envelope-overlay")
    overlay.click()
    time.sleep(2.2)
    driver.save_screenshot(str(OUT / "home_mid_animation.png"))

    time.sleep(3.2)
    driver.save_screenshot(str(OUT / "home_open.png"))

    results["overlay_classes"] = driver.find_element(By.ID, "envelope-overlay").get_attribute("class")
    results["body_classes"] = driver.find_element(By.TAG_NAME, "body").get_attribute("class")
    results["music_button_classes"] = driver.find_element(By.ID, "music-toggle").get_attribute("class")
    results["audio_state"] = driver.execute_script(
        "const a = document.getElementById('wedding-audio'); return {paused: a.paused, muted: a.muted, currentTime: a.currentTime};"
    )
    print(json.dumps(results, indent=2))
finally:
    driver.quit()
