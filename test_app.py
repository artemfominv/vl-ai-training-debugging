import pytest
from app import format_username

def test_format_username_valid_email():
    """Test the happy path - valid email with firstname.lastname format"""
    result = format_username("jane.doe@example.com")
    assert result == "Doe, Jane"

def test_format_username_another_valid_email():
    """Test another valid email"""
    result = format_username("john.smith@company.org")
    assert result == "Smith, John"

def test_format_username_none_input():
    """Test that None input raises ValueError"""
    with pytest.raises(ValueError, match="Email cannot be None"):
        format_username(None)

def test_format_username_empty_string():
    """Test that empty string raises ValueError"""
    with pytest.raises(ValueError, match="Email cannot be empty"):
        format_username("")

def test_format_username_no_at_symbol():
    """Test email without @ symbol raises ValueError"""
    with pytest.raises(ValueError, match="Email must contain @ symbol"):
        format_username("jane.doe.example.com")

def test_format_username_no_period_in_name():
    """Test email without period in name part raises ValueError"""
    with pytest.raises(ValueError, match="Email name part must contain a period"):
        format_username("admin@example.com")

def test_format_username_multiple_periods_in_name():
    """Test email with multiple periods in name part raises ValueError"""
    with pytest.raises(ValueError, match="Email name part must have exactly one period"):
        format_username("jane.marie.doe@example.com")

def test_format_username_only_at_symbol():
    """Test email with only @ symbol raises ValueError"""
    with pytest.raises(ValueError, match="Invalid email format"):
        format_username("@")

def test_format_username_period_only_before_at():
    """Test email with only period before @ raises ValueError"""
    with pytest.raises(ValueError, match="Both first and last name parts must be non-empty"):
        format_username(".@example.com")

def test_format_username_single_name_before_at():
    """Test email with single name before @ (no period) raises ValueError"""
    with pytest.raises(ValueError, match="Email name part must contain a period"):
        format_username("singlename@example.com")
