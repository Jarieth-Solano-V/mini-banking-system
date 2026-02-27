from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Optional


@dataclass(frozen=True)
class Transaction:
    """
    Representa un movimiento dentro de una cuenta.

    - type: tipo de movimiento (DEPOSIT, WITHDRAW, TRANSFER_OUT, TRANSFER_IN)
    - amount: monto del movimiento (Decimal)
    - timestamp: fecha y hora del movimiento
    - description: texto opcional
    - related_account: cuenta relacionada (para transferencias)
    """
    type: str
    amount: Decimal
    timestamp: datetime
    description: str = ""
    related_account: Optional[str] = None