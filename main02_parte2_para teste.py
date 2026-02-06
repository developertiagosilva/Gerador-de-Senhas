import random 
import FreeSimpleGUI as sg # Agora usando a versão livre!
import os 

class PassGen:
    def __init__(self):
        sg.theme='Black'
        layout = [
            [sg.Text('Site/Software', size=(15,1)), sg.Input(key='Site', size=(20,1))],
            [sg.Text('E-mail/Usuário', size=(15,1)), sg.Input(key='usuario', size=(20,1))],
            [sg.Text('Quantidade de caracteres'), 
             sg.Combo(values=list(range(1, 31)), key='total_chars', default_value=8, size=(3,1))],
            [sg.Output(size=(32,10))], # Tamanho ajustado para caber na tela
            [sg.Button('Gerar Senha')]
        ]

        self.janela = sg.Window('Gerador de Senhas', layout)
   
    def Iniciar(self):
        while True:
            evento, valores = self.janela.read()
            if evento == sg.WINDOW_CLOSED:
                break
            if evento == 'Gerar Senha':
                # Aqui você chamaria sua lógica de gerar senha
                print(f"Botão clicado! Site: {valores['Site']}")













gen = PassGen()
gen.Iniciar()