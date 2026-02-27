class InvalidAmountError(Exception):
    """Raised when the amount is zero or negative."""
    pass


class InsufficientFundsError(Exception):
    """Raised when the withdrawal or transfer amount exceeds the account balance."""
    pass


class AccountNotFoundError(Exception):
    """Raised when the account number does not exist."""
    pass


class DuplicateAccountError(Exception):
    """Raised when the account number already exists."""
    pass


#¿Por qué agregué pass? R/ Hace explícito que la clase no tiene lógica adicional. 