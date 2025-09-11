def fibonacci(n):
	seq = []
	a, b = 0, 1
	for _ in range(n):
		seq.append(a)
		a, b = b, a + b
	return seq

if __name__ == "__main__":
	letra = input("Digite a letra A para ver a sequência de Fibonacci: ").strip().upper()
	if letra == 'A':
		try:
			n = int(input("Quantos termos da sequência você deseja? "))
			print(f"Sequência de Fibonacci com {n} termos:")
			print(fibonacci(n))
		except ValueError:
			print("Por favor, digite um número inteiro válido.")
	else:
		print("Você não digitou a letra A.")
