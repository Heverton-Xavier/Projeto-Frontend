import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time


class TestCheckout:
    """Testes automatizados da interface de vendas - Todos os 10 produtos com 3 cenários cada"""

    # ==========================================
    # PRODUTO 1: TECLADO MECÂNICO (R$ 300,00)
    # ==========================================
    
    def test_produto1_teclado_sem_cupom(self, driver, html_path):
        """Teclado (R$300) x1, sem cupom = R$ 300,00"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("⌨️ Teclado Mecânico - R$ 300,00")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 300,00", f"Esperado R$ 300,00, mas obteve {resultado}"

    def test_produto1_teclado_cupom_senac10(self, driver, html_path):
        """Teclado (R$300) x1, cupom SENAC10 = R$ 270,00"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("⌨️ Teclado Mecânico - R$ 300,00")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 270,00", f"Esperado R$ 270,00, mas obteve {resultado}"

    def test_produto1_teclado_cupom_fatese20(self, driver, html_path):
        """Teclado (R$300) x1, cupom FATESE20 = R$ 240,00"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("⌨️ Teclado Mecânico - R$ 300,00")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 240,00", f"Esperado R$ 240,00, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 2: MOUSE GAMER (R$ 120,00)
    # ==========================================

    def test_produto2_mouse_sem_cupom(self, driver, html_path):
        """Mouse (R$120) x1, sem cupom = R$ 120,00"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖱️ Mouse Gamer - R$ 120,00")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 120,00", f"Esperado R$ 120,00, mas obteve {resultado}"

    def test_produto2_mouse_cupom_senac10(self, driver, html_path):
        """Mouse (R$120) x1, cupom SENAC10 = R$ 108,00"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖱️ Mouse Gamer - R$ 120,00")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 108,00", f"Esperado R$ 108,00, mas obteve {resultado}"

    def test_produto2_mouse_cupom_fatese20(self, driver, html_path):
        """Mouse (R$120) x1, cupom FATESE20 = R$ 96,00"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖱️ Mouse Gamer - R$ 120,00")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 96,00", f"Esperado R$ 96,00, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 3: MONITOR 4K (R$ 1.899,90)
    # ==========================================

    def test_produto3_monitor_sem_cupom(self, driver, html_path):
        """Monitor 4K (R$1.899,90) x1, sem cupom = R$ 1.899,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖥️ Monitor 4K - R$ 1.899,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 1.899,90", f"Esperado R$ 1.899,90, mas obteve {resultado}"

    def test_produto3_monitor_cupom_senac10(self, driver, html_path):
        """Monitor 4K (R$1.899,90) x1, cupom SENAC10 = R$ 1.709,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖥️ Monitor 4K - R$ 1.899,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 1.709,91", f"Esperado R$ 1.709,91, mas obteve {resultado}"

    def test_produto3_monitor_cupom_fatese20(self, driver, html_path):
        """Monitor 4K (R$1.899,90) x1, cupom FATESE20 = R$ 1.519,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖥️ Monitor 4K - R$ 1.899,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 1.519,92", f"Esperado R$ 1.519,92, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 4: HEADSET GAMER (R$ 459,90)
    # ==========================================

    def test_produto4_headset_sem_cupom(self, driver, html_path):
        """Headset (R$459,90) x1, sem cupom = R$ 459,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🎧 Headset Gamer - R$ 459,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 459,90", f"Esperado R$ 459,90, mas obteve {resultado}"

    def test_produto4_headset_cupom_senac10(self, driver, html_path):
        """Headset (R$459,90) x1, cupom SENAC10 = R$ 413,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🎧 Headset Gamer - R$ 459,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 413,91", f"Esperado R$ 413,91, mas obteve {resultado}"

    def test_produto4_headset_cupom_fatese20(self, driver, html_path):
        """Headset (R$459,90) x1, cupom FATESE20 = R$ 367,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🎧 Headset Gamer - R$ 459,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 367,92", f"Esperado R$ 367,92, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 5: CAIXA DE SOM BLUETOOTH (R$ 89,90)
    # ==========================================

    def test_produto5_caixasom_sem_cupom(self, driver, html_path):
        """Caixa de Som (R$89,90) x1, sem cupom = R$ 89,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🔊 Caixa de Som Bluetooth - R$ 89,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 89,90", f"Esperado R$ 89,90, mas obteve {resultado}"

    def test_produto5_caixasom_cupom_senac10(self, driver, html_path):
        """Caixa de Som (R$89,90) x1, cupom SENAC10 = R$ 80,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🔊 Caixa de Som Bluetooth - R$ 89,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 80,91", f"Esperado R$ 80,91, mas obteve {resultado}"

    def test_produto5_caixasom_cupom_fatese20(self, driver, html_path):
        """Caixa de Som (R$89,90) x1, cupom FATESE20 = R$ 71,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🔊 Caixa de Som Bluetooth - R$ 89,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 71,92", f"Esperado R$ 71,92, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 6: NOTEBOOK ULTRABOOK (R$ 1.499,90)
    # ==========================================

    def test_produto6_notebook_sem_cupom(self, driver, html_path):
        """Notebook (R$1.499,90) x1, sem cupom = R$ 1.499,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("💻 Notebook Ultrabook - R$ 1.499,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 1.499,90", f"Esperado R$ 1.499,90, mas obteve {resultado}"

    def test_produto6_notebook_cupom_senac10(self, driver, html_path):
        """Notebook (R$1.499,90) x1, cupom SENAC10 = R$ 1.349,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("💻 Notebook Ultrabook - R$ 1.499,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 1.349,91", f"Esperado R$ 1.349,91, mas obteve {resultado}"

    def test_produto6_notebook_cupom_fatese20(self, driver, html_path):
        """Notebook (R$1.499,90) x1, cupom FATESE20 = R$ 1.199,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("💻 Notebook Ultrabook - R$ 1.499,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 1.199,92", f"Esperado R$ 1.199,92, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 7: MOUSE PAD XXL (R$ 39,90)
    # ==========================================

    def test_produto7_mousepad_sem_cupom(self, driver, html_path):
        """Mouse Pad (R$39,90) x1, sem cupom = R$ 39,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🐭 Mouse Pad XXL - R$ 39,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 39,90", f"Esperado R$ 39,90, mas obteve {resultado}"

    def test_produto7_mousepad_cupom_senac10(self, driver, html_path):
        """Mouse Pad (R$39,90) x1, cupom SENAC10 = R$ 35,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🐭 Mouse Pad XXL - R$ 39,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 35,91", f"Esperado R$ 35,91, mas obteve {resultado}"

    def test_produto7_mousepad_cupom_fatese20(self, driver, html_path):
        """Mouse Pad (R$39,90) x1, cupom FATESE20 = R$ 31,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🐭 Mouse Pad XXL - R$ 39,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 31,92", f"Esperado R$ 31,92, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 8: CONTROLE XBOX (R$ 299,90)
    # ==========================================

    def test_produto8_controle_sem_cupom(self, driver, html_path):
        """Controle (R$299,90) x1, sem cupom = R$ 299,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🎮 Controle Xbox - R$ 299,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 299,90", f"Esperado R$ 299,90, mas obteve {resultado}"

    def test_produto8_controle_cupom_senac10(self, driver, html_path):
        """Controle (R$299,90) x1, cupom SENAC10 = R$ 269,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🎮 Controle Xbox - R$ 299,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 269,91", f"Esperado R$ 269,91, mas obteve {resultado}"

    def test_produto8_controle_cupom_fatese20(self, driver, html_path):
        """Controle (R$299,90) x1, cupom FATESE20 = R$ 239,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🎮 Controle Xbox - R$ 299,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 239,92", f"Esperado R$ 239,92, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 9: WEBCAM 4K (R$ 749,90)
    # ==========================================

    def test_produto9_webcam_sem_cupom(self, driver, html_path):
        """Webcam (R$749,90) x1, sem cupom = R$ 749,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("📸 Webcam 4K - R$ 749,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 749,90", f"Esperado R$ 749,90, mas obteve {resultado}"

    def test_produto9_webcam_cupom_senac10(self, driver, html_path):
        """Webcam (R$749,90) x1, cupom SENAC10 = R$ 674,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("📸 Webcam 4K - R$ 749,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 674,91", f"Esperado R$ 674,91, mas obteve {resultado}"

    def test_produto9_webcam_cupom_fatese20(self, driver, html_path):
        """Webcam (R$749,90) x1, cupom FATESE20 = R$ 599,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("📸 Webcam 4K - R$ 749,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 599,92", f"Esperado R$ 599,92, mas obteve {resultado}"

    # ==========================================
    # PRODUTO 10: IMPRESSORA 3D (R$ 2.999,90)
    # ==========================================

    def test_produto10_impressora3d_sem_cupom(self, driver, html_path):
        """Impressora 3D (R$2.999,90) x1, sem cupom = R$ 2.999,90"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖨️ Impressora 3D - R$ 2.999,90")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 2.999,90", f"Esperado R$ 2.999,90, mas obteve {resultado}"

    def test_produto10_impressora3d_cupom_senac10(self, driver, html_path):
        """Impressora 3D (R$2.999,90) x1, cupom SENAC10 = R$ 2.699,91"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖨️ Impressora 3D - R$ 2.999,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("SENAC10")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 2.699,91", f"Esperado R$ 2.699,91, mas obteve {resultado}"

    def test_produto10_impressora3d_cupom_fatese20(self, driver, html_path):
        """Impressora 3D (R$2.999,90) x1, cupom FATESE20 = R$ 2.399,92"""
        driver.get(html_path)
        produto_select = Select(driver.find_element(By.ID, "sel-produto"))
        produto_select.select_by_visible_text("🖨️ Impressora 3D - R$ 2.999,90")
        driver.find_element(By.ID, "txt-cupom").send_keys("FATESE20")
        driver.find_element(By.ID, "btn-calcular-total").click()
        resultado = driver.find_element(By.ID, "txt-resultado-total").text
        assert resultado == "R$ 2.399,92", f"Esperado R$ 2.399,92, mas obteve {resultado}"

    # ==========================================
    # TESTE TDD: BORDA VERMELHA E VERDE
    # ==========================================

    def test_cupom_invalido_borda_vermelha(self, driver, html_path):
        """TDD: Campo de cupom inválido deve ter borda vermelha"""
        driver.get(html_path)
        campo_cupom = driver.find_element(By.ID, "txt-cupom")
        campo_cupom.clear()
        campo_cupom.send_keys("INVALIDO")
        campo_cupom.send_keys("\t")
        time.sleep(0.5)
        classes = campo_cupom.get_attribute("class")
        assert "borda-vermelha" in classes, \
            f"Campo deveria ter classe 'borda-vermelha', mas tem classes: {classes}"

    def test_cupom_valido_borda_verde(self, driver, html_path):
        """TDD: Cupom válido deve ter borda verde"""
        driver.get(html_path)
        campo_cupom = driver.find_element(By.ID, "txt-cupom")
        campo_cupom.clear()
        campo_cupom.send_keys("SENAC10")
        campo_cupom.send_keys("\t")
        time.sleep(0.5)
        classes = campo_cupom.get_attribute("class")
        assert "borda-verde" in classes, \
            f"Campo deveria ter classe 'borda-verde', mas tem classes: {classes}"