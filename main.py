import pyautogui
pyautogui.PAUSE = 1
#pegar numero de processos 
numero_de_protocolo = "73130472025" "73120202025"
#pesquisar no sigapce
pyautogui.click(x=1941, y=284)
pyautogui.click(x=1921, y=242)
for item in numero_de_protocolo:
    pyautogui.click(x=1928, y=397)
    pyautogui.write(item)
    pyautogui.press("enter")
    pyautogui.click(x=1925, y=282)
    pyautogui.tripleClickclick(x=1922, y=147)

#copiar email e colar no zimbra
#colar mensagem 
#editar numero de protocolo
#mandar email
#reiniciar



