from pathlib import Path
import json

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PROJECT_ROOT = Path(__file__).resolve().parents[3]
CONFIG_PATH = PROJECT_ROOT / "config" / "web_config.json"


def load_config():
    with CONFIG_PATH.open(encoding="utf-8-sig") as config_file:
        return json.load(config_file)


def scrape(config):
    """Navigate through Sandbox and return the configured number of hockey rows."""
    options = webdriver.ChromeOptions()
    for argument in config["browser_arguments"]:
        options.add_argument(argument)
    driver = webdriver.Chrome(options=options)
    selectors = config["selectors"]
    fields = config["fields"]
    try:
        wait = WebDriverWait(driver, config["wait_timeout_seconds"])
        driver.get(config["url"])
        wait.until(EC.element_to_be_clickable((By.XPATH, selectors["sandbox_link"]))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, selectors["hockey_page_link"]))).click()
        table = wait.until(EC.presence_of_element_located((By.XPATH, selectors["table"])))
        rows = []
        for row in table.find_elements(By.XPATH, selectors["rows"]):
            cells = [cell.text.strip() for cell in row.find_elements(By.XPATH, selectors["cells"])]
            if len(cells) == len(fields):
                rows.append(dict(zip(fields, cells)))
            if len(rows) == config["expected_rows"]:
                break
        if len(rows) != config["expected_rows"]:
            raise RuntimeError(f"Expected {config['expected_rows']} rows; got {len(rows)}")
        return rows
    finally:
        driver.quit()


def main():
    config = load_config()
    rows = scrape(config)
    output_path = PROJECT_ROOT / config["output_json"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as output:
        json.dump(
            rows,
            output,
            indent=config["json_indent"],
            ensure_ascii=config["json_ensure_ascii"],
        )
    print(f"Saved {len(rows)} rows to {output_path}")


if __name__ == "__main__":
    main()
