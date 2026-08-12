import pytest

from student_account import BankAccount


def test_deposit_increases_balance():
    account = BankAccount("Alice", 100)
    assert account.deposit(50) == 150


def test_init_valid():
    account = BankAccount("Bob", 200)
    assert account.owner == "Bob"
    assert account.balance == 200


def test_init_empty_owner_raises_error():
    with pytest.raises(ValueError, match="Owner name cannot be empty"):
        BankAccount("", 100)


def test_init_negative_balance_raises_error():
    with pytest.raises(ValueError, match="Opening balance cannot be negative"):
        BankAccount("Alice", -50)


def test_balance_property():
    account = BankAccount("Alice", 100)
    assert account.balance == 100


def test_transaction_count_property():
    account = BankAccount("Alice", 100)
    assert account.transaction_count == 0
    account.deposit(50)
    assert account.transaction_count == 1


def test_withdraw_decreases_balance():
    account = BankAccount("Alice", 100)
    assert account.withdraw(30) == 70


def test_withdraw_insufficient_funds_raises_error():
    account = BankAccount("Alice", 50)
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(100)


def test_withdraw_invalid_amount_raises_error():
    account = BankAccount("Alice", 100)
    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.withdraw(-10)


def test_transfer_to_valid():
    alice = BankAccount("Alice", 100)
    bob = BankAccount("Bob", 50)
    result = alice.transfer_to(bob, 30)
    assert alice.balance == 70
    assert bob.balance == 80
    assert result == 70


def test_transfer_to_invalid_target_raises_error():
    account = BankAccount("Alice", 100)
    with pytest.raises(TypeError, match="Target must be a BankAccount"):
        account.transfer_to("Bob", 50)


def test_monthly_interest_positive_rate():
    account = BankAccount("Alice", 1200)
    interest = account.monthly_interest(0.12)
    assert interest == 12
    assert account.balance == 1212


def test_monthly_interest_negative_rate_raises_error():
    account = BankAccount("Alice", 1000)
    with pytest.raises(ValueError, match="Annual rate cannot be negative"):
        account.monthly_interest(-0.05)


def test_statement():
    account = BankAccount("Alice", 100)
    account.deposit(50)
    statement = account.statement()
    assert "Owner: Alice" in statement
    assert "Balance: 150.00" in statement
    assert "Transactions: 1" in statement


def test_statement_no_transactions():
    account = BankAccount("Alice", 100)
    statement = account.statement()
    assert "No transactions" in statement
