# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.

frutas = {'Banana': 14.90, 'Uva': 7.98, 'Kiwi': 3.79}
fruta = input("Digite nome da fruta: ")
if fruta in frutas:
    print(f"Preço da {fruta} é: R$ {frutas[fruta]:.2f}")
else:
    print("Essa fruta não existe em nosso sistema!")
    