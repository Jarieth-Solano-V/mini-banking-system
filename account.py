# Permite usar el nombre de la clase dentro de la misma clase
# sin problemas de referencia futura (útil en type hints como "Account")
from __future__ import annotations

# Decimal se usa para manejar dinero correctamente
# float puede generar errores como 0.1 + 0.2 != 0.3
from decimal import Decimal

# Union nos permite aceptar múltiples tipos en un type hint
from typing import Union

# Importamos nuestras excepciones personalizadas
from exceptions import InvalidAmountError, InsufficientFundsError

from datetime import datetime

from transaction import Transaction


# Creamos un alias llamado Money
# Esto significa que un monto puede ser int, str o Decimal
Money = Union[int, str, Decimal]


class Account:
    # Constructor de la clase
    def __init__(self, account_number: str, owner_name: str, initial_balance: Money = 0):
        
        # Guardamos número de cuenta (privado por convención)
        self._account_number = account_number
        
        # Guardamos nombre del dueño
        self._owner_name = owner_name
        
        # Convertimos el balance inicial a Decimal
        self._balance = self._to_decimal(initial_balance)

        self._transactions: list[Transaction] = []
        
        # Regla de negocio:
        # No se puede crear una cuenta con saldo negativo
        if self._balance < Decimal("0"):
            raise InvalidAmountError("Initial balance cannot be negative.")


    # Property de solo lectura para número de cuenta
    # Se coloca Setter porque se puede modificar desde afuera
    @property
    def account_number(self) -> str:
        return self._account_number


    # Property de solo lectura para dueño
    # Se coloca Setter porque se puede modificar desde afuera
    @property
    def owner_name(self) -> str:
        return self._owner_name


    # Property de solo lectura para balance
    # No definimos setter → no se puede modificar desde afuera
    @property
    def balance(self) -> Decimal:
        return self._balance


    # Método para depositar dinero
    def deposit(self, amount: Money) -> None:
        
        # Convertimos el monto a Decimal
        amount = self._to_decimal(amount)
        
        # Validamos que sea mayor que 0
        self._validate_positive_amount(amount)
        
        # Sumamos al balance
        self._balance += amount


    # Método para retirar dinero
    def withdraw(self, amount: Money) -> None:
        
        amount = self._to_decimal(amount)
        self._validate_positive_amount(amount)

        # Regla de negocio:
        # No se puede retirar más de lo que hay
        if amount > self._balance:
            raise InsufficientFundsError("Insufficient funds for withdrawal.")

        # Restamos el dinero
        self._balance -= amount


    # Método para transferir dinero a otra cuenta
    def transfer_to(self, other: "Account", amount: Money) -> None:
        
        # No permitir transferirse a sí mismo
        if other is self:
            raise InvalidAmountError("Cannot transfer to the same account.")

        amount = self._to_decimal(amount)
        self._validate_positive_amount(amount)

        # Validamos antes de hacer cualquier modificación
        if amount > self._balance:
            raise InsufficientFundsError("Insufficient funds for transfer.")

        # Primero restamos a la cuenta origen
        self._balance -= amount
        
        # Segundo sumamos a la cuenta destino
        # Accedemos directamente porque estamos dentro de la misma clase
        other._balance += amount  


    # Método privado para validar montos positivos
    def _validate_positive_amount(self, amount: Decimal) -> None:
        if amount <= Decimal("0"):
            raise InvalidAmountError("Amount must be greater than zero.")


    # Método privado que convierte cualquier monto válido a Decimal
    def _to_decimal(self, amount: Money) -> Decimal:
        try:
            # Convertimos usando str para evitar problemas con floats
            return Decimal(str(amount))
        except Exception as exc:
            raise InvalidAmountError(f"Invalid amount: {amount!r}") from exc
    
    def _record(self, tx_type: str, amount: Decimal, description: str = "", related_account: str | None = None) -> None:
        self._transactions.append(
         Transaction(
            type=tx_type,
            amount=amount,
            timestamp=datetime.utcnow(),
            description=description,
            related_account=related_account,
        )
    )
        
    def get_transactions(self):
       """
        Devuelve el historial de transacciones.
        Se devuelve como tupla para evitar modificación externa.
       """
       return tuple(self._transactions)



    # Representación oficial del objeto (útil para debugging)
    def __repr__(self) -> str:
        return (
            f"Account(account_number={self._account_number!r}, "
            f"owner_name={self._owner_name!r}, "
            f"balance={self._balance})"
        )