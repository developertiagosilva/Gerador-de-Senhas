import random #GERAR SENHA ALEATORIO
#import PySimpleGUI as sg #INTERFACE GRAFICO
# Em vez de: import PySimpleGUI as sg
import FreeSimpleGUI as sg
import os #CRIAÇÃO DE ARQUIVOS
# from playsound import playsound


class PassGen:
    def __init__(self):
        #Layout
        sg.theme('Black')
        # playsound('scary-horror-theme-song-382733.mp3')
        # sg.set_options(theme='Black')
        layout = [
            [sg.Text('Site/Software', size=(10,1)),
            sg.Input(key='site', size=(20,1))],
            [sg.Text('E-mail/Usuário', size=(10,1)), 
            sg.Input(key='usuario', size=(20,1))],
            [sg.Text('Quantidade de caracteres'), sg.Combo(values=list(
                range(30)), key='total_chars', default_value=1, size=(3,1))],
            [sg.Output(size=(32,5))],
            [sg.Button('Gerar Senha')]
        ]

        #Declarar janela
        self.janela = sg.Window('Password GErador', layout)
        
    def Iniciar(self):
        while True:
            evento, valores = self.janela.read()
            if evento == sg.WINDOW_CLOSED:
                break
            if evento == 'Gerar Senha':
                nova_senha = self.gerar_senha(valores)
                print(nova_senha)
                self.salvar_senha(nova_senha, valores)

    def gerar_senha(self,valores):
        char_list = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
        chars = random.choices(char_list,k=int(valores['total_chars']))
        new_pass = ''.join(chars)
        return new_pass
    
    def salvar_senha (self, nova_senha, valores):
        with open('senhas.txt','a',newline='') as arquivo:
            arquivo.write(f"site:{valores['site']}, usuario:{valores['usuario']}, nova senha: {nova_senha}")
        
        print('Arquivo salvo')

gen = PassGen()
gen.Iniciar()


"""

# Em vez de: import PySimpleGUI as sg
import FreeSimpleGUI as sg

# Remova tudo de tema
layout = [[sg.Text('Teste')], [sg.Button('OK')]]
window = sg.Window('Janela', layout)
event, values = window.read()
window.close()

"""