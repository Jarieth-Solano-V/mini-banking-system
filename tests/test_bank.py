import pytest
from decimal import Decimal

from bank import Bank
from exceptions import AccountNotFoundError, DuplicateAccountError, InsufficientFundsError


@pytest.fixture
def bank():
    b = Bank()
    b.create_account("001", "Juan", "100")
    b.create_account("002", "Maria", "20")
    return b


def test_create_account_success(bank):
    acc = bank.create_account("003", "Pedro", "10")
    assert acc.account_number == "003"
    assert acc.balance == Decimal("10")


def test_create_account_duplicate_raises(bank):
    with pytest.raises(DuplicateAccountError):
        bank.create_account("001", "Otro", "0")


def test_get_account_not_found_raises(bank):
    with pytest.raises(AccountNotFoundError):
        bank.get_account("999")


def test_bank_transfer_success(bank):
    bank.transfer("001", "002", "30")
    assert bank.get_account("001").balance == Decimal("70")
    assert bank.get_account("002").balance == Decimal("50")


def test_bank_transfer_insufficient_funds(bank):
    with pytest.raises(InsufficientFundsError):
        bank.transfer("002", "001", "9999")


