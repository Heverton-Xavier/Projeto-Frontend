import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os


@pytest.fixture
def driver():
    """Fixture que inicia e fecha o navegador para cada teste"""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def html_path():
    """Retorna o caminho absoluto do arquivo HTML"""
    # Pega o diretório atual (tests) e sobe um nível
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    html_file = os.path.join(base_dir, "index.html")
    return "file:///" + html_file