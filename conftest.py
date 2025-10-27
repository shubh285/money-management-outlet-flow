# Shared pytest fixtures or hooks can be placed here.
# The `page` fixture is provided by pytest-playwright.

import os
import pytest


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    storage_path = "/home/shekru/Desktop/playwright automation outlet/.auth/storage.json"
    if os.path.exists(storage_path):
        return {**(browser_context_args or {}), "storage_state": storage_path}
    return browser_context_args
