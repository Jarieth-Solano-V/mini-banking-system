import pytest
from decimal import Decimal

from account import Account
from exceptions import InvalidAmountError, InsufficientFundsError


@pytest.fixture
def acc_a():
    return Account("001", "Juan", "100.00")


@pytest.fixture
def acc_b():
    return Account("002", "Maria", "50.00")


def test_deposit_increases_balance(acc_a):
    acc_a.deposit("25.50")
    assert acc_a.balance == Decimal("125.50")


def test_deposit_rejects_zero_or_negative(acc_a):
    with pytest.raises(InvalidAmountError):
        acc_a.deposit("0")
    with pytest.raises(InvalidAmountError):
        acc_a.deposit("-10")


def test_withdraw_decreases_balance(acc_a):
    acc_a.withdraw("40")
    assert acc_a.balance == Decimal("60.00")


def test_withdraw_rejects_insufficient_funds(acc_a):
    with pytest.raises(InsufficientFundsError):
        acc_a.withdraw("1000")


def test_transfer_moves_money_between_accounts(acc_a, acc_b):
    acc_a.transfer_to(acc_b, "30")
    assert acc_a.balance == Decimal("70.00")
    assert acc_b.balance == Decimal("80.00")


def test_transfer_rejects_same_account(acc_a):
    with pytest.raises(InvalidAmountError):
        acc_a.transfer_to(acc_a, "10")