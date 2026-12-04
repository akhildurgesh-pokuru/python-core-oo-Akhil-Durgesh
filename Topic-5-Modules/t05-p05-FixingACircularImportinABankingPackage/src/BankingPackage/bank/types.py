# Defines shared interfaces used by account and transaction modules.
# Protocols avoid direct dependencies between the two modules.

from typing import Protocol


class AccountLike(Protocol):
    account_id: str
    balance: float


class TransactionLike(Protocol):
    transaction_id: str
    amount: float