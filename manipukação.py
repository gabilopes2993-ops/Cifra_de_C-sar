# texto = "Eu gosto de maçã"
# print(texto.split("gosto"))
# print("-".join(texto.split(" ")))
# print(texto.upper())
# print(texto.lower())
# print(texto.strip())
# print(len(texto))
# print(len(texto.replace(" ", "")))


# nome = input("Digite seu nome: ".upper()).strip()
# print("Seu nome está cadastrado")

# def senha():
#       senha = input("Digite sua senha: ".upper())

#       if len (senha) > 6:
#         print("A senha deve ter pelo menos 6 caracteres")

#       else:
#        print("Senha cadastrada com sucesso")



#        if not senha.isdigit():
#         return print("Apenas números")
    
# senha()

# def Verificar():
#     texto = (input("Escreva o seu texto e eu escrevo a quantidade de letras: ".upper())).strip()
#     return print(f"Sua frase tem: {(len(texto.replace(" ", " ")))} letras \npalavras: {(len(texto.split(" ")))} ") 

# Verificar()


alfabeto = "abcdefghijklmnopqrstuvwxyz"
 
def cifra_cesar(texto, chave):
    resultado = ""
 
    for letra in texto:
        if letra.lower() in alfabeto:
            posicao = alfabeto.index(letra.lower())
            nova_posicao = (posicao + chave) % 26
            nova_letra = alfabeto[nova_posicao]
 
            if letra.isupper():
                resultado += nova_letra.upper()
            else:
                resultado += nova_letra
        else:
            resultado += letra  
 
    return resultado
 
while True:
 mensagem = input("Digite a mensagem: ")
 chave = int(input("Digite o número de deslocamneto: "))
 
 print("Mensagem criptografada:", cifra_cesar(mensagem, chave))
