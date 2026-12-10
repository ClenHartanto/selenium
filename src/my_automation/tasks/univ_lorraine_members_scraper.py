from pathlib import Path
import json
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PROJECT_ROOT = Path(__file__).resolve().parents[3]
CONFIG_PATH = PROJECT_ROOT / "config" / "lorraine_config.json"


def load_config():
    with CONFIG_PATH.open(encoding="utf-8-sig") as source:
        return json.load(source)


def scrape_first_25_members(config):
    options = webdriver.ChromeOptions()
    for argument in config["browser_arguments"]:
        options.add_argument(argument)
    driver = webdriver.Chrome(options=options)
    selectors = config["selectors"]
    fields = config["header_key_normalization"]
    try:
        wait = WebDriverWait(driver, config["wait_timeout_seconds"])
        driver.get(config["url"])
        table = wait.until(EC.presence_of_element_located(
            (By.XPATH, selectors["table"])
        ))
        headers = [
            cell.text.strip()
            for cell in table.find_elements(By.XPATH, selectors["headers"])
        ]
        rows = []
        for row in table.find_elements(By.XPATH, selectors["rows"]):
            values = [
                cell.text.strip()
                for cell in row.find_elements(By.XPATH, selectors["cells"])
            ]
            if not values:
                continue
            if headers and len(headers) == len(values):
                record = {
                    re.sub(
                        fields["pattern"],
                        fields["replacement"],
                        header.lower(),
                    ).strip(fields["strip_characters"]): value
                    for header, value in zip(headers, values)
                }
            else:
                record = {
                    config["fallback_column_key_template"].format(index=index): value
                    for index, value in enumerate(values, start=1)
                }
            rows.append(record)
            if len(rows) == config["expected_rows"]:
                break
        if len(rows) != config["expected_rows"]:
            raise RuntimeError(
                f"Expected {config['expected_rows']} member rows; found {len(rows)}"
            )
        return rows
    finally:
        driver.quit()


def main():
    config = load_config()
    rows = scrape_first_25_members(config)
    output_path = PROJECT_ROOT / config["output_json"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(
        rows,
        indent=config["json_indent"],
        ensure_ascii=config["json_ensure_ascii"],
    )
    output_path.write_text(
        serialized + config["json_trailing_newline"],
        encoding="utf-8",
    )
    print(f"Saved {len(rows)} member records to {output_path}")


if __name__ == "__main__":
    main()
