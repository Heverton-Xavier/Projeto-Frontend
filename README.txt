# 🛒 Projeto Frontend - Faturamento de Vendas

**Faculdade de Tecnologia do Senac (FATESE)**  
**Curso:** Análise e Desenvolvimento de Sistemas (ADS)  
**Disciplina:** Qualidade e Teste de Software  
**Professor:** Carlos Bruno Oliveira Lopes  
**Equipe:** Equipe 2 - Frontend e Web  

---

## 📋 Sobre o Projeto

Este projeto consiste em uma **loja virtual simulada** com sistema de faturamento de vendas, desenvolvido como parte da atividade avaliativa da disciplina de Qualidade e Teste de Software.

O sistema permite:
- Selecionar produtos de um catálogo com 10 itens
- Informar quantidades
- Aplicar cupons de desconto (SENAC10 e FATESE20)
- Calcular o total da compra
- Exibir notificação de pedido enviado

### 🧪 Testes Automatizados

Foram desenvolvidos **32 testes automatizados** utilizando:
- **Pytest** - Framework de testes
- **Selenium WebDriver** - Automação de navegador
- **TDD (Test-Driven Development)** - Ciclo Red-Green-Refactor

---

## 🛍️ Produtos Disponíveis

| # | Produto | Preço |
|---|---------|-------|
| 1 | ⌨️ Teclado Mecânico | R$ 300,00 |
| 2 | 🖱️ Mouse Gamer | R$ 120,00 |
| 3 | 🖥️ Monitor 4K | R$ 1.899,90 |
| 4 | 🎧 Headset Gamer | R$ 459,90 |
| 5 | 🔊 Caixa de Som Bluetooth | R$ 89,90 |
| 6 | 💻 Notebook Ultrabook | R$ 1.499,90 |
| 7 | 🐭 Mouse Pad XXL | R$ 39,90 |
| 8 | 🎮 Controle Xbox | R$ 299,90 |
| 9 | 📸 Webcam 4K | R$ 749,90 |
| 10 | 🖨️ Impressora 3D | R$ 2.999,90 |

### 🏷️ Cupons de Desconto

| Cupom | Desconto |
|-------|----------|
| `SENAC10` | 10% |
| `FATESE20` | 20% |

---

## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.13 ou superior
- Google Chrome instalado
- Pip (gerenciador de pacotes Python)

### Crie e ative o ambiente virtual

Windows:

python -m venv venv
venv\Scripts\activate
=====================================

Linux/Mac:

python3 -m venv venv
source venv/bin/activate
======================================

Instale as dependências

pip install -r requirements.txt
======================================

Execute os testes

cd tests
pytest test_checkout.py -v
======================================