from bank import Bank

from exceptions import (
    InvalidAmountError,
    InsufficientFundsError,
    AccountNotFoundError,
    DuplicateAccountError
)


def print_account_info(account):
    """
    Función auxiliar para imprimir información básica de la cuenta.
    """
    print(
        f"Cuenta: {account.account_number} | "
        f"Dueño: {account.owner_name} | "
        f"Saldo: {account.balance}"
    )


def print_account_history(account):
    """
    Imprime el historial de transacciones de la cuenta.
    """
    print(f"\n--- Historial de la cuenta {account.account_number} ---")

    for tx in account.get_transactions():
        print(
            f"[{tx.timestamp}] "
            f"{tx.type} "
            f"{tx.amount} "
            f"{'(Relacionado con: ' + tx.related_account + ')' if tx.related_account else ''}"
        )


def main():
    print("=== CREANDO BANCO ===")

    bank = Bank()

    print("\n=== CREANDO CUENTAS ===")

    bank.create_account("001", "Juan", "100.50")
    bank.create_account("002", "Maria", "20")

    acc1 = bank.get_account("001")
    acc2 = bank.get_account("002")

    print_account_info(acc1)
    print_account_info(acc2)

    print("\n=== OPERACIONES ===")

    acc1.deposit("50")
    acc2.withdraw("5")
    bank.transfer("001", "002", "30")

    print_account_info(acc1)
    print_account_info(acc2)

    print("\n=== PRUEBAS DE ERRORES ===")

    try:
        bank.transfer("002", "001", "10")
    except InsufficientFundsError as e:
        print(f"Error capturado: {e}")

    try:
        bank.create_account("001", "Pedro", "10")
    except DuplicateAccountError as e:
        print(f"Error capturado: {e}")

    try:
        bank.get_account("999")
    except AccountNotFoundError as e:
        print(f"Error capturado: {e}")

    try:
        acc1.deposit("-10")
    except InvalidAmountError as e:
        print(f"Error capturado: {e}")

    print("\n=== HISTORIAL DE MOVIMIENTOS ===")

    print_account_history(acc1)
    print_account_history(acc2)


if __name__ == "__main__":
    main()