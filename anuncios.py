import pandas as pd
import pyautogui
import pyperclip
import time

# ======================================
# CONFIGURAÇÕES
# ======================================

ARQUIVO = "DepositoAtualizado.xlsx"

# Coordenadas da pesquisa da Shopee
X_PESQUISA = 330
Y_PESQUISA = 390

TEMPO_ENTRE_ACOES = 1
TEMPO_CONFERENCIA = 5

# ======================================

LINHA_INICIAL = int(input("Começar em qual linha? "))

print("\nVocê tem 5 segundos para deixar a aba da Shopee aberta.")
time.sleep(5)

df = pd.read_excel(ARQUIVO)

for linha in range(LINHA_INICIAL - 1, len(df)):

    sku = str(df.iloc[linha, 7]).strip()  # Coluna H

    if sku == "" or sku.lower() == "nan":
        continue

    print(f"Linha {linha + 1} | SKU: {sku}")

    # Clica na pesquisa
    pyautogui.click(X_PESQUISA, Y_PESQUISA)
    time.sleep(TEMPO_ENTRE_ACOES)

    # Limpa o campo
    pyautogui.hotkey("ctrl", "a")
    time.sleep(TEMPO_ENTRE_ACOES)

    # Cola o SKU
    pyperclip.copy(sku)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(TEMPO_ENTRE_ACOES)

    # Pesquisa
    pyautogui.press("enter")

    print("Aguardando conferência...")
    time.sleep(TEMPO_CONFERENCIA)

print("Finalizado.")
