
# JOGO DE ADIVINHACAO DE PALAVRAS

palavra = "PYTHON"

letras_descobertas = []

letras_utilizadas = []

erros = 0

limite_erros = 6

print("=" * 35)

print(" JOGO DE ADIVINHACAO")

print("=" * 35)

while erros < limite_erros:

    # Exibe a palavra parcialmente descoberta

    print("\n Palavra: ", end="")

    for letra in palavra:

        if letra in letras_descobertas:

            print(letra, end=" ")

        else:

            print("_", end=" ")

    print(f"\n Erros: {erros}/{limite_erros}")

    # Verificar se o jogador descobriu a palavra
    if all(letra in letras_descobertas for letra in palavra):
        break

    # Pedir o palpite
    palpite = input("Digite uma letra: ").upper()

    # Validar a entrada
    if len(palpite) != 1 or not palpite.isalpha():
        print("Digite apenas uma letra!")
        continue

    # Verificar se a letra já foi utilizada
    if palpite in letras_utilizadas:
        print("Essa letra já foi utilizada!")
        continue

    # Adicionar a letra na lista de utilizadas
    letras_utilizadas.append(palpite)

    # Verificar se a letra existe na palavra
    if palpite in palavra:

        print("Você acertou!")

        letras_descobertas.append(palpite)

    else:

        print("Você errou!")
        erros += 1

# Resultado final

print("\n" + "=" * 35)

# Verificar se ganhou ou perdeu
if all(letra in letras_descobertas for letra in palavra):

    print("PARABÉNS! VOCÊ VENCEU!")

else:

    print("QUE PENA! VOCÊ PERDEU!")

print(f"A palavra secreta era: {palavra}")

print("=" * 35)
