"""
Configuration management module.
"""
import yaml
from pathlib import Path
from typing import Dict, Any


class Config:
    """Manage application configuration."""

    DEFAULT_CONFIG = {
        'ai': {
            'model': 'claude-sonnet-4-5-20250929',
            'max_tokens': 1024,
            'temperature': 0.7
        },
        'storage': {
            'vocabulary_file': 'data/vocabulary.json'
        },
        'export': {
            'format': 'csv',
            'anki_deck_name': 'German Vocabulary',
            'fields': [
                'german_word',
                'translation',
                'definition',
                'example',
                'pronunciation'
            ]
        },
        'language': {
            'learning': 'german',
            'native': 'english'
        }
    }

    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                user_config = yaml.safe_load(f)
                # Merge with defaults
                return self._merge_configs(self.DEFAULT_CONFIG, user_config or {})
        return self.DEFAULT_CONFIG.copy()

    def _merge_configs(self, default: Dict, user: Dict) -> Dict:
        """Recursively merge user config with defaults."""
        result = default.copy()
        for key, value in user.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_configs(result[key], value)
            else:
                result[key] = value
        return result

    def get(self, key_path: str, default=None):
        """
        Get configuration value using dot notation.

        Example: config.get('ai.model')
        """
        keys = key_path.split('.')
        value = self.config

        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default

        return value

    def get_all(self) -> Dict[str, Any]:
        """Get all configuration."""
        return self.config.copy()
