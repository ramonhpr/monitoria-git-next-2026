# ENCONTRE OS 3 ERROS

# Simulador de Saque de Dinheiro
# Recebe de entrada o quanto quer sacar e mostra o saldo restante. O programa deve terminar quando o saldo chegar a zero.
# Ou se receber zero como valor do saque.
saldo = 500

while saldo > 0:
    saque = float(input("Quanto você deseja sacar? "))
    
    if saque == 0:
        break
    # Se o usuário digitar um valor maior que o saldo
    if saque > saldo:
        print("Saldo insuficiente!")
    else:
        saldo = saldo - saque
        print("Saque realizado! Saldo atual: ", saldo)

print("Seu saldo acabou.")
