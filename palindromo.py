def main():
    texto = input("Digite uma palavra ou frase: ").strip()
    texto_normalizado = "".join(texto.lower().split())

    if texto_normalizado == texto_normalizado[::-1]:
        print("É palíndromo.")
    else:
        print("Não é palíndromo.")

if __name__ == "__main__":
    main()
