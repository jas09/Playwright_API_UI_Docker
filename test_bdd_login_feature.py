import pytest
from pytest_bdd import given, when, then, parsers, scenarios

scenarios('features/login.feature')

@pytest.fixture
def shared_data():
    return {}


