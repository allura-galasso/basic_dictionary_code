import unittest
from dictionary_bst import DictionaryBST
from dictionary_bst import Node

class TestDictionaryBST(unittest.TestCase):

    def setUp(self):
        """Set up a DictionaryBST instance for testing."""
        self.dictionary = DictionaryBST()

    def test_insert_and_search(self):
        """Test inserting and searching for words in the dictionary."""

        # Insert words into the dictionary
        self.dictionary.insert("banana", "A yellow fruit.")
        self.dictionary.insert("apple", "A red fruit.")
        self.dictionary.insert("cherry", "A smaller red fruit.")

        # Test searching for words
        self.assertEqual(self.dictionary.search("banana"), "A yellow fruit.")
        self.assertEqual(self.dictionary.search("apple"), "A red fruit.")
        self.assertEqual(self.dictionary.search("cherry"), "A smaller red fruit.")

    def test_update_existing_word(self):
        """Test updating the meaning of an existing word."""

        # Insert a word and then update its meaning
        self.dictionary.insert("apple", "A red fruit.")
        self.dictionary.insert("apple", "A big red fruit.")

        # Check if the meaning is updated
        self.assertEqual(self.dictionary.search("apple"), "A big red fruit.")

    def test_search_nonexistent_word(self):
        """Test searching for a word that does not exist in the dictionary."""

        # Check if searching for a non-existent word returns None
        self.assertIsNone(self.dictionary.search("mango"))

    def test_print_alphabetical(self):
        """Test printing all entries in alphabetical order."""

        # Insert multiple words and check the alphabetical order
        entries = {
            "banana": "A yellow fruit.",
            "apple": "A red fruit.",
            "cherry": "A smaller red fruit."
        }
        # Expected sorted order
        expected_sorted = [
            ("apple", "A red fruit."),
            ("banana", "A yellow fruit."),
            ("cherry", "A smaller red fruit.")
        ]
        # Insert entries into the dictionary
        for word, meaning in entries.items():
            self.dictionary.insert(word, meaning)

        # Check if the printed entries match the expected sorted order
        self.assertEqual(self.dictionary.print_alphabetical(), expected_sorted)

    def test_init_with_entries(self):
        """Test initializing the dictionary with existing entries."""

        # Initialize the dictionary with some entries
        init_entries = {
            "allura": "the name of this programmer.",
            "abby": "the name of this programmer's friend.",
        }
        dictionary_with_init = DictionaryBST(init_entries)

        # Check if the entries are correctly initialized
        self.assertEqual(dictionary_with_init.search("allura"), init_entries["allura"])
        self.assertEqual(dictionary_with_init.search("abby"), init_entries["abby"])

if __name__ == '__main__':
    unittest.main()