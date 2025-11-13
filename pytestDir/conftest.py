import pytest


@pytest.fixture(scope="session")  #scope =module
def preSetupWork():
    print("I setup browser instance")