from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from utils import write_json, init_json

SEARCH_TERM = "ps5"
URL = "https://www.amazon.com.br"


def run_scraper():
    # Inicializa arquivo JSON
    init_json()

    browser = webdriver.Firefox()
    browser.get(URL)

    # Pesquisa
    search_box = browser.find_element(By.ID, "twotabsearchtextbox")
    search_box.send_keys(SEARCH_TERM)
    search_box.send_keys(Keys.ENTER)
    time.sleep(2)

    isNextDisabled = False

    while not isNextDisabled:

        print("Coletando página...")

        # Container dos resultados
        result_container = browser.find_element(
            By.CSS_SELECTOR,
            'div.s-main-slot.s-result-list.s-search-results.sg-row'
        )

        items = result_container.find_elements(
            By.XPATH,
            './/div[@data-component-type="s-search-result"]'
        )

        print(f"Encontrados {len(items)} itens")

        for item in items:

            # Título
            try:
                title = item.find_element(By.TAG_NAME, "h2").text
            except:
                title = ""

            # Link
            try:
                link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
            except:
                link = ""

            # Preço
            try:
                price = item.find_element(By.CLASS_NAME, "a-price").text.replace("\n", ".")
            except:
                price = ""

            # Imagem
            try:
                img = item.find_element(By.CLASS_NAME, "s-image").get_attribute("src")
            except:
                img = ""

            write_json({
                "title": title,
                "price": price,
                "link": link,
                "image": img
            })

        # Botão de próxima página
        try:
            next_btn = browser.find_element(By.CLASS_NAME, "s-pagination-next")
            next_class = next_btn.get_attribute("class")

            if "s-pagination-disabled" in next_class:
                isNextDisabled = True
                break

            next_btn.click()
            time.sleep(2)

        except:
            isNextDisabled = True

    browser.quit()


if __name__ == "__main__":
    run_scraper()
