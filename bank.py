# Importamos Dict para tipar el diccionario correctamente
from typing import Dict

# Importamos nuestra clase Account
from account import Account

# Importamos excepciones personalizadas
from exceptions import (
    AccountNotFoundError,
    DuplicateAccountError
)


class Bank:
    """
    Bank representa la entidad que administra múltiples cuentas.

    Responsabilidades:
    - Crear cuentas
    - Garantizar que los números de cuenta sean únicos
    - Buscar cuentas por número
    - Gestionar transferencias entre cuentas
    """

    def __init__(self):
        """
        Constructor del banco.

        Inicializa un diccionario privado donde:
        - key   -> número de cuenta (str)
        - value -> objeto Account
        """
        self._accounts: Dict[str, Account] = {}

    def create_account(self, account_number: str, owner_name: str, initial_balance=0) -> Account:
        """
        Crea una nueva cuenta bancaria.

        Parámetros:
        - account_number: Número único de cuenta.
        - owner_name: Nombre del dueño.
        - initial_balance: Saldo inicial.

        Retorna:
        - El objeto Account creado.

        Lanza:
        - DuplicateAccountError si el número de cuenta ya existe.
        """

        # Verificamos si la cuenta ya existe
        if account_number in self._accounts:
            raise DuplicateAccountError("Account number already exists.")

        # Creamos el objeto Account
        account = Account(account_number, owner_name, initial_balance)

        # Guardamos la cuenta en el diccionario
        self._accounts[account_number] = account

        return account

    def get_account(self, account_number: str) -> Account:
        """
        Busca una cuenta por su número.

        Parámetros:
        - account_number: Número de cuenta a buscar.

        Retorna:
        - El objeto Account correspondiente.

        Lanza:
        - AccountNotFoundError si la cuenta no existe.
        """

        # Validamos que exista la cuenta
        if account_number not in self._accounts:
            raise AccountNotFoundError("Account not found.")

        return self._accounts[account_number]

    def transfer(self, from_account_number: str, to_account_number: str, amount) -> None:
        """
        Realiza una transferencia entre dos cuentas.

        Parámetros:
        - from_account_number: Número de cuenta origen.
        - to_account_number: Número de cuenta destino.
        - amount: Monto a transferir.

        Lanza:
        - AccountNotFoundError si alguna cuenta no existe.
        - InsufficientFundsError si no hay fondos suficientes.
        - InvalidAmountError si el monto es inválido.
        """

        # Obtenemos ambas cuentas usando el método get_account
        # (Esto garantiza validación automática de existencia)
        from_account = self.get_account(from_account_number)
        to_account = self.get_account(to_account_number)

        # Delegamos la lógica de transferencia a la clase Account
        from_account.transfer_to(to_account, amount)