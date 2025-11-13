"""
Basic tests for the vocabulary module.
"""
import sys
import os
import tempfile
import json
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from vocabulary import VocabularyManager


def test_vocabulary_manager():
    """Test basic vocabulary manager functionality."""

    # Use a temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        temp_file = f.name

    try:
        # Create manager
        manager = VocabularyManager(temp_file)

        # Add a word
        word_data = {
            'german_word': 'Haus',
            'translation': 'house',
            'definition': 'A building for human habitation',
            'example': 'Das ist mein Haus. (That is my house.)',
            'source': 'test'
        }

        result = manager.add_word(word_data)
        assert result is True, "Failed to add word"

        # Check if word exists
        assert manager.word_exists('Haus'), "Word should exist"
        assert manager.word_exists('haus'), "Should be case-insensitive"

        # Try to add duplicate
        result = manager.add_word(word_data)
        assert result is False, "Should not add duplicate"

        # Get word
        entry = manager.get_word('Haus')
        assert entry is not None, "Should find word"
        assert entry['german_word'] == 'Haus'
        assert entry['translation'] == 'house'

        # Get all words
        all_words = manager.get_all_words()
        assert len(all_words) == 1, "Should have one word"

        # Update word
        manager.update_word('Haus', {'translation': 'home'})
        entry = manager.get_word('Haus')
        assert entry['translation'] == 'home', "Should update translation"

        # Search
        results = manager.search_words('Haus')
        assert len(results) == 1, "Should find word in search"

        results = manager.search_words('home')
        assert len(results) == 1, "Should find by translation"

        # Statistics
        stats = manager.get_statistics()
        assert stats['total_words'] == 1
        assert stats['words_with_examples'] == 1

        # Delete word
        result = manager.delete_word('Haus')
        assert result is True, "Should delete word"
        assert not manager.word_exists('Haus'), "Word should not exist"

        print("✓ All vocabulary tests passed!")

    finally:
        # Clean up
        if os.path.exists(temp_file):
            os.unlink(temp_file)


if __name__ == '__main__':
    test_vocabulary_manager()
