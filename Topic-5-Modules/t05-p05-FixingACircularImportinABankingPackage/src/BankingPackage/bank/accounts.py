# Manages bank accounts.
# Imports Transaction only for static type checking.

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transactions import Transaction


class Account:
    def __init__(self, account_id: str):
        self.account_id = account_id
        self.transactions: list[Transaction] = []