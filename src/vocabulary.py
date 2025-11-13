"""
Vocabulary management module for storing and retrieving German words.
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path


class VocabularyManager:
    """Manages vocabulary storage and retrieval."""

    def __init__(self, storage_path: str = "data/vocabulary.json"):
        self.storage_path = Path(storage_path)
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        self.vocabulary = self._load_vocabulary()

    def _load_vocabulary(self) -> List[Dict]:
        """Load vocabulary from JSON file."""
        if self.storage_path.exists():
            try:
                with open(self.storage_path, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if not content:
                        return []
                    return json.loads(content)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def _save_vocabulary(self):
        """Save vocabulary to JSON file."""
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(self.vocabulary, f, ensure_ascii=False, indent=2)

    def add_word(self, word_data: Dict) -> bool:
        """
        Add a new word to the vocabulary.

        Args:
            word_data: Dictionary containing word information
                Required: german_word
                Optional: translation, definition, example, source, pronunciation

        Returns:
            True if word was added, False if it already exists
        """
        german_word = word_data.get('german_word', '').strip()

        if not german_word:
            raise ValueError("german_word is required")

        # Check if word already exists
        if self.word_exists(german_word):
            return False

        # Create full word entry
        entry = {
            'german_word': german_word,
            'translation': word_data.get('translation', ''),
            'definition': word_data.get('definition', ''),
            'example': word_data.get('example', ''),
            'pronunciation': word_data.get('pronunciation', ''),
            'source': word_data.get('source', 'manual'),
            'date_added': datetime.now().isoformat(),
            'review_count': 0
        }

        self.vocabulary.append(entry)
        self._save_vocabulary()
        return True

    def word_exists(self, german_word: str) -> bool:
        """Check if a word already exists in vocabulary."""
        return any(
            entry['german_word'].lower() == german_word.lower()
            for entry in self.vocabulary
        )

    def get_word(self, german_word: str) -> Optional[Dict]:
        """Get a specific word entry."""
        for entry in self.vocabulary:
            if entry['german_word'].lower() == german_word.lower():
                return entry
        return None

    def get_all_words(self) -> List[Dict]:
        """Get all vocabulary entries."""
        return self.vocabulary.copy()

    def update_word(self, german_word: str, updates: Dict) -> bool:
        """Update an existing word entry."""
        for entry in self.vocabulary:
            if entry['german_word'].lower() == german_word.lower():
                entry.update(updates)
                self._save_vocabulary()
                return True
        return False

    def delete_word(self, german_word: str) -> bool:
        """Delete a word from vocabulary."""
        initial_length = len(self.vocabulary)
        self.vocabulary = [
            entry for entry in self.vocabulary
            if entry['german_word'].lower() != german_word.lower()
        ]

        if len(self.vocabulary) < initial_length:
            self._save_vocabulary()
            return True
        return False

    def search_words(self, query: str) -> List[Dict]:
        """Search for words matching a query."""
        query_lower = query.lower()
        return [
            entry for entry in self.vocabulary
            if query_lower in entry['german_word'].lower()
            or query_lower in entry.get('translation', '').lower()
        ]

    def get_statistics(self) -> Dict:
        """Get vocabulary statistics."""
        return {
            'total_words': len(self.vocabulary),
            'words_with_examples': sum(
                1 for entry in self.vocabulary if entry.get('example')
            ),
            'words_with_pronunciation': sum(
                1 for entry in self.vocabulary if entry.get('pronunciation')
            ),
            'sources': list(set(
                entry.get('source', 'unknown') for entry in self.vocabulary
            ))
        }
