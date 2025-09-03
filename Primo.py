def eh_primo(n):
	if n < 2:
		return False
	for i in range(2, int(n ** 0.5) + 1):
		if n % i == 0:
			return False
	return True

if __name__ == "__main__":
	try:
		numero = int(input("Digite um número inteiro: "))
		if eh_primo(numero):
			print(f"{numero} é primo!")
		else:
			print(f"{numero} não é primo.")
	except ValueError:
		print("Por favor, digite um número inteiro válido.")
