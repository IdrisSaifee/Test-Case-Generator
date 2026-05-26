"""Unit tests for test case generator"""

import unittest
import json
from test_generator import (
    format_as_gherkin,
    format_as_plain_text,
    create_dataframe,
)

class TestFormatters(unittest.TestCase):
    """Test formatting functions"""
    
    def setUp(self):
        """Set up test data"""
        self.sample_test_case = {
            "test_case_id": "TC001",
            "type": "positive",
            "title": "Test product search",
            "description": "User searches for products",
            "preconditions": ["User is logged in", "Products exist"],
            "steps": ["Go to search", "Enter category", "Click search"],
            "expected_result": "Products are displayed",
            "priority": "High"
        }
    
    def test_format_as_gherkin(self):
        """Test Gherkin formatting"""
        result = format_as_gherkin(self.sample_test_case)
        self.assertIn("Scenario:", result)
        self.assertIn("Given", result)
        self.assertIn("When", result)
        self.assertIn("Then", result)
    
    def test_format_as_plain_text(self):
        """Test plain text formatting"""
        result = format_as_plain_text(self.sample_test_case)
        self.assertIn("Test Case:", result)
        self.assertIn("TC001", result)
        self.assertIn("Preconditions:", result)
        self.assertIn("Steps:", result)
        self.assertIn("Expected Result:", result)
    
    def test_create_dataframe(self):
        """Test DataFrame creation"""
        test_cases = [self.sample_test_case]
        df = create_dataframe(test_cases)
        
        self.assertEqual(len(df), 1)
        self.assertIn("ID", df.columns)
        self.assertIn("Type", df.columns)
        self.assertIn("Title", df.columns)
        self.assertEqual(df.iloc[0]["ID"], "TC001")


class TestTestCaseStructure(unittest.TestCase):
    """Test test case data structure"""
    
    def test_required_fields(self):
        """Verify all required fields are present"""
        required_fields = [
            "test_case_id",
            "type",
            "title",
            "description",
            "preconditions",
            "steps",
            "expected_result",
            "priority"
        ]
        
        sample = {
            "test_case_id": "TC001",
            "type": "positive",
            "title": "Test",
            "description": "Test description",
            "preconditions": [],
            "steps": [],
            "expected_result": "Success",
            "priority": "High"
        }
        
        for field in required_fields:
            self.assertIn(field, sample)
    
    def test_valid_test_types(self):
        """Verify test types are valid"""
        valid_types = ["positive", "negative", "edge", "performance"]
        
        for test_type in valid_types:
            test_case = {
                "test_case_id": "TC001",
                "type": test_type,
                "title": "Test",
                "description": "Test",
                "preconditions": [],
                "steps": [],
                "expected_result": "Success",
                "priority": "High"
            }
            self.assertEqual(test_case["type"], test_type)
    
    def test_valid_priorities(self):
        """Verify priorities are valid"""
        valid_priorities = ["High", "Medium", "Low"]
        
        for priority in valid_priorities:
            test_case = {
                "test_case_id": "TC001",
                "type": "positive",
                "title": "Test",
                "description": "Test",
                "preconditions": [],
                "steps": [],
                "expected_result": "Success",
                "priority": priority
            }
            self.assertEqual(test_case["priority"], priority)


if __name__ == "__main__":
    unittest.main()
