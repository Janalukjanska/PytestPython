#Fixtures
import pytest


@pytest.fixture(scope="module")  #scope =module
def preWork():
    print("I setup module instance")
    return "fail"


@pytest.fixture(scope="function")  #scope =module
def secondWork():
    print("I setup secondWork instance")
    yield #pause
    print("tear down validation")

@pytest.mark.smoke
def test_initialCheck(preWork, secondWork):
    print("This is first test")
    assert preWork == "fail"

@pytest.mark.skip
def test_secondCheck(preSetupWork, secondWork):
    print("This is second test")