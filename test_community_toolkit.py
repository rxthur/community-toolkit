
import unittest
from unittest.mock import patch

from community_toolkit import (
    welcome_message,
    create_announcement,
    create_rules
)


class TestCommunityToolkit(unittest.TestCase):

    @patch("builtins.input", return_value="My Community")
    def test_welcome_message(self, mock_input):
        result = welcome_message()
        self.assertIn("My Community", result)
        self.assertIn("Welcome", result)

    @patch("builtins.input", side_effect=["Update", "New features coming soon"])
    def test_create_announcement(self, mock_input):
        result = create_announcement()
        self.assertIn("UPDATE", result)
        self.assertIn("New features coming soon", result)

    def test_create_rules(self):
        result = create_rules()
        self.assertIn("Be respectful", result)
        self.assertIn("community moderators", result)


if __name__ == "__main__":
    unittest.main()
