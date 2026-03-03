# bibliotecas = pacotes de código
# vamos usar o > pip install pyautogui

import pyautogui   
import time

#pyautogui.click -> clica
#pyautogui.write -> escreve um texto
#pyautogui.press -> aperta uma tecla
#pyautogui.hotkey -> aperta um atalho(hotkey)
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# Passo a passo do nosso programa
# Passo 1: Entrar no sistema da empresa
# abriria o navegador
pyautogui.press("win")
pyautogui.write("brave")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
# Fazer uma pausa maior pro site carregar
time.sleep(3)

# Passo 2: Fazer Login
# Clicar no campo de email
pyautogui.click(x=933, y=420)
pyautogui.write("schaeferinvestimentos@gmail.com")
pyautogui.press("tab") # passar para o próximo campo
pyautogui.write("Qualquer senha")
pyautogui.press("tab") # passar para o próximo campo
pyautogui.press("enter") # clicar no botão de login
# fazer uma pausa maior pro site carregar
time.sleep(3)

# Passo 3: Abrir a base de dados
# pip install pandas openpyxl
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    # Passo 4: Cadastrar 1 produto
    # codigo
    pyautogui.click(x=888, y=308) #clicar no campo do código
    codigo = str(tabela.loc[linha, "codigo"])   
    pyautogui.write(codigo)
    pyautogui.press("tab") # passar para o próximo campo
    # marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab") 
    # tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab") 
    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab") 
    # preço
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab") 
    # custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab") 
    # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") # passar para o botao enviar

    pyautogui.press("enter") # clicar no enviar
    # voltar para o inicio da tela 
    pyautogui.scroll(5000)
    
    
# Passo 5: Repetir o passo 4 ate acabar a lista de produtos 