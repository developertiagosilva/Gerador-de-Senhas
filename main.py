import random
import string


def password_generator(len_pass = 8):
    letras_options = string.ascii_letters
    numeros_options = string.digits
    caracter_option = string.punctuation
    todas = letras_options + numeros_options + caracter_option

    password_user = ""

    for digit in range(0, len_pass):
        digit = random.choice(todas)
        password_user = password_user + digit

    return password_user  

user_choice = input("Quantos digitos na senha? ")
if user_choice.isdigit():
    user_choice = int(user_choice)
else:
    print("Entrada inválida!")
    quit()

resposta = password_generator(len_pass=user_choice)
print(f"Senha Gerada: {resposta}")