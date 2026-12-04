# Dynamically loads payment provider modules.
# Raises a custom exception if the requested provider is unavailable.

from importlib import import_module
import pkgutil

from . import providers
from .exceptions import ProviderNotFoundError


def get_provider(name):
    available = sorted(
        module.name
        for module in pkgutil.iter_modules(providers.__path__)
    )

    if name not in available:
        raise ProviderNotFoundError(
            f"'{name}' not found. Available: {', '.join(available)}"
        )

    return import_module(f".providers.{name}", package="payments")