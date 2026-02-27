from bank import Bank
from exceptions import (
    InvalidAmountError,
    InsufficientFundsError,
    AccountNotFoundError,
    DuplicateAccountError
)


def main():
    print("=== CREANDO BANCO ===")

    # Creamos una instancia del banco
    bank = Bank()

    print("\n=== CREANDO CUENTAS ===")

    # Creamos cuentas a través del banco, esto para utilizar las demas funciones de Bancos
    try:
        bank.create_account("001", "Juan", "100.50")
        print("Se creo correctamente")
    except DuplicateAccountError as e:
        print(f"Error capturado correctamente: {e}")

    bank.create_account("002", "Maria", "20")

    # Obtenemos las cuentas para mostrar su estado
    acc1 = bank.get_account("001")
    acc2 = bank.get_account("002")

    # Consultamos las cuentas obtenidas  
    print(f"Cuenta 001 saldo: {acc1.balance}")
    print(f"Cuenta 002 saldo: {acc2.balance}")
    
    print("\n=== TRANSFERENCIA CORRECTA ===")
    
    # Se transfiere 30 de cuenta 001 a 002 
    bank.transfer("001", "002", "30")

    print(f"Cuenta 001 saldo: {acc1.balance}")
    print(f"Cuenta 002 saldo: {acc2.balance}")

    print("\n=== ERROR: CUENTA INEXISTENTE ===")

    try:
        bank.get_account("999")
    except AccountNotFoundError as e:
        print(f"Error capturado correctamente: {e}")

    print("\n=== ERROR: CUENTA DUPLICADA ===")

    try:
        bank.create_account("001", "Pedro", "50")
    except DuplicateAccountError as e:
        print(f"Error capturado correctamente: {e}")

    print("\n=== ERROR: FONDOS INSUFICIENTES ===")

    try:
        bank.transfer("002", "001", "9999")
    except InsufficientFundsError as e:
        print(f"Error capturado correctamente: {e}")

    print("\n=== ERROR: MONTO INVALIDO ===")

    try:
        bank.transfer("001", "002", "-10")
    except InvalidAmountError as e:
        print(f"Error capturado correctamente: {e}")

    print("\n=== ESTADO FINAL ===")
    print(f"Cuenta 001 saldo: {acc1.balance}")
    print(f"Cuenta 002 saldo: {acc2.balance}")


if __name__ == "__main__":
    main()