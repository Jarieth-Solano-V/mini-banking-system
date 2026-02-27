# Importamos la clase Account
from account import Account

# Importamos nuestras excepciones personalizadas
from exceptions import InvalidAmountError, InsufficientFundsError

from transaction import Transaction



# Función auxiliar para imprimir el estado de una cuenta
# Esto evita repetir código cada vez que queramos mostrar información
def print_account_state(account: Account) -> None:
    print(
        f"Cuenta: {account.account_number} | "
        f"Dueño: {account.owner_name} | "
        f"Saldo: {account.balance}"
    )


def main():
    # ================================
    # CREACIÓN DE CUENTAS
    # ================================
    print("=== CREANDO CUENTAS ===")

    # Creamos dos cuentas con saldo inicial
    acc1 = Account(account_number="001", owner_name="Juan", initial_balance="100.50")
    acc2 = Account(account_number="002", owner_name="Maria", initial_balance="20")

    # Mostramos su estado inicial
    print_account_state(acc1)
    print_account_state(acc2)

    # ================================
    # DEPÓSITO
    # ================================
    print("\n=== DEPOSITO ===")

    # Depositamos dinero en la cuenta 1
    acc1.deposit("50")

    # Mostramos el nuevo saldo
    print_account_state(acc1)

    # ================================
    # RETIRO CORRECTO
    # ================================
    print("\n=== RETIRO OK ===")

    # Retiramos dinero válido de la cuenta 2
    acc2.withdraw("10")

    # Mostramos el saldo actualizado
    print_account_state(acc2)

    # ================================
    # TRANSFERENCIA CORRECTA
    # ================================
    print("\n=== TRANSFERENCIA OK ===")

    # Transferimos dinero de acc1 a acc2
    acc1.transfer_to(acc2, "30.25")

    # Mostramos los nuevos saldos
    print_account_state(acc1)
    print_account_state(acc2)

    # ================================
    # ERROR: RETIRAR MÁS DE LO DISPONIBLE
    # ================================
    print("\n=== PRUEBA ERROR: RETIRAR MAS DE LO QUE HAY ===")

    try:
        # Intentamos retirar más dinero del disponible
        acc2.withdraw("9999")

    except InsufficientFundsError as e:
        # Capturamos el error esperado
        print(f"Error capturado correctamente: {e}")

    # ================================
    # ERROR: MONTO NEGATIVO
    # ================================
    print("\n=== PRUEBA ERROR: MONTO NEGATIVO ===")

    try:
        # Intentamos depositar un monto negativo
        acc1.deposit("-5")

    except InvalidAmountError as e:
        # Capturamos el error esperado
        print(f"Error capturado correctamente: {e}")

    # ================================
    # ERROR: TRANSFERENCIA A SI MISMO
    # ================================
    print("\n=== PRUEBA ERROR: TRANSFERENCIA A SI MISMO ===")

    try:
        # Intentamos transferir a la misma cuenta
        acc1.transfer_to(acc1, "10")

    except InvalidAmountError as e:
        # Capturamos el error esperado
        print(f"Error capturado correctamente: {e}")

    # ================================
    # PRUEBA DE ENCAPSULAMIENTO
    # ================================
    print("\n=== PRUEBA ENCAPSULAMIENTO ===")

    try:
        # Intentamos modificar directamente el balance
        # Esto debería fallar porque no existe un setter
        acc1.balance = 999999

    except AttributeError as e:
        print(f"Encapsulamiento correcto (AttributeError): {e}")

    # ================================
    # ESTADO FINAL
    # ================================
    print("\n=== ESTADO FINAL ===")

    # Mostramos cómo quedaron las cuentas
    print_account_state(acc1)
    print_account_state(acc2)

    print("\n=== HISTORIAL CUENTA 001 ===")
    for tx in acc1.get_transactions():
       print(tx)

    print("\n=== HISTORIAL CUENTA 002 ===")
    for tx in acc2.get_transactions():
       print(tx)


# Punto de entrada del programa
# Esto permite que main() se ejecute solo si el archivo
# se ejecuta directamente y no si es importado
if __name__ == "__main__":
    main()