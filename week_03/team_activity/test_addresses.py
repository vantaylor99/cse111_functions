from address import extract_city, extract_state, extract_zipcode
import pytest


def test_extract_city():
    """Test to see if the extract_city function is working"""
    assert extract_city("2565 Storm King Ave, Montrose, CO 81401") == "Montrose"
    assert extract_city("2565 Storm King Ave, Lehi, CO 81401") == "Lehi"
    assert extract_city("2565 Storm King Ave, Timbuktu, CO 81401") == "Timbuktu"


def test_extract_state():
    """Test to see if the extract_state function is working"""
    assert extract_state("2565 Storm King Ave, Montrose, CO 81401") == "CO"


def test_extract_zipcode():
    """Test to see if the extract_zipcode function is working"""
    assert extract_zipcode("2565 Storm King Ave, Montrose, CO 81401") == "81401"
    








# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])