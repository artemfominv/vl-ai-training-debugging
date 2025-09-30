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

# Edge case tests for format_username method

def test_format_username_none_input():
    """Test None input - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must be a non-empty string"):
        format_username(None)

def test_format_username_empty_string():
    """Test empty string input - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must be a non-empty string"):
        format_username("")

def test_format_username_no_at_symbol():
    """Test email without @ symbol - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must contain @ symbol"):
        format_username("jane.doe")

def test_format_username_no_period_in_name():
    """Test email without period in name part - should raise ValueError"""
    with pytest.raises(ValueError, match="Name part must contain a period"):
        format_username("admin@example.com")

def test_format_username_multiple_periods_in_name():
    """Test email with multiple periods in name part - should raise ValueError"""
    with pytest.raises(ValueError, match="Name part must contain exactly one period"):
        format_username("jane.marie.doe@example.com")

def test_format_username_only_at_symbol():
    """Test input with only @ symbol - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must have a name part before @"):
        format_username("@")

def test_format_username_at_symbol_at_start():
    """Test email starting with @ - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must have a name part before @"):
        format_username("@example.com")

def test_format_username_at_symbol_at_end():
    """Test email ending with @ - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must have a domain part after @"):
        format_username("jane.doe@")

def test_format_username_multiple_at_symbols():
    """Test email with multiple @ symbols - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must contain exactly one @ symbol"):
        format_username("jane.doe@test@example.com")

def test_format_username_period_at_start_of_name():
    """Test email with period at start of name part - should raise ValueError"""
    with pytest.raises(ValueError, match="Both first and last name must be non-empty"):
        format_username(".jane@example.com")

def test_format_username_period_at_end_of_name():
    """Test email with period at end of name part - should raise ValueError"""
    with pytest.raises(ValueError, match="Both first and last name must be non-empty"):
        format_username("jane.@example.com")

def test_format_username_only_period():
    """Test input with only period - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must contain @ symbol"):
        format_username(".")

def test_format_username_whitespace_input():
    """Test input with only whitespace - should raise ValueError"""
    with pytest.raises(ValueError, match="Email must be a non-empty string"):
        format_username("   ")

def test_format_username_special_characters():
    """Test email with special characters in name - should raise ValueError"""
    with pytest.raises(ValueError, match="Name part must contain a period"):
        format_username("jane-doe@example.com")

def test_format_username_numbers_in_name():
    """Test email with numbers in name part"""
    result = format_username("jane.doe123@example.com")
    assert result == "Doe123, Jane"

def test_format_username_single_character_names():
    """Test email with single character first/last names"""
    result = format_username("j.d@example.com")
    assert result == "D, J"

def test_format_username_case_sensitivity():
    """Test that capitalization works correctly"""
    result = format_username("JANE.DOE@EXAMPLE.COM")
    assert result == "Doe, Jane"

def test_format_username_mixed_case():
    """Test mixed case input"""
    result = format_username("jAnE.dOe@example.com")
    assert result == "Doe, Jane"

def test_format_username_whitespace_around_email():
    """Test email with leading/trailing whitespace - should be trimmed"""
    result = format_username("  jane.doe@example.com  ")
    assert result == "Doe, Jane"
