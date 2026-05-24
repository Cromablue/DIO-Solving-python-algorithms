def main():
    notas = [float(input(f"Digite a {i + 1}ª nota: ")) for i in range(3)]
    media = sum(notas) / len(notas)
    print(f"Média das notas: {media:.2f}")

if __name__ == "__main__":
    main()
