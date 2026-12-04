# Manages bank transactions.
# Imports Account only for static type checking.

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .accounts import Account


class Transaction:
    def __init__(
        self,
        transaction_id: str,
        account: Account,
        amount: float
    ):
        self.transaction_id = transaction_id
        self.account = account
        self.amount = amount