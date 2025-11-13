"""
AI Agent module for generating translations, definitions, and examples.
Uses Anthropic's Claude API.
"""
import os
from typing import Dict, Optional
from anthropic import Anthropic


class AIAgent:
    """AI agent for enhancing vocabulary with translations and examples."""

    def __init__(self, api_key: Optional[str] = None, model: str = "claude-sonnet-4-5-20250929"):
        """
        Initialize AI agent.

        Args:
            api_key: Anthropic API key (or from ANTHROPIC_API_KEY env var)
            model: Claude model to use
        """
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        if not self.api_key:
            raise ValueError(
                "Anthropic API key required. Set ANTHROPIC_API_KEY environment variable "
                "or pass api_key parameter."
            )

        self.client = Anthropic(api_key=self.api_key)
        self.model = model

    def enrich_word(self, german_word: str, context: Optional[str] = None) -> Dict:
        """
        Generate comprehensive information about a German word.

        Args:
            german_word: The German word to analyze
            context: Optional context where the word was found

        Returns:
            Dictionary with translation, definition, example, and pronunciation
        """
        prompt = self._build_prompt(german_word, context)

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                temperature=0.7,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            content = response.content[0].text
            return self._parse_response(content)

        except Exception as e:
            print(f"AI enrichment failed: {e}")
            return {
                'translation': '',
                'definition': '',
                'example': '',
                'pronunciation': ''
            }

    def _build_prompt(self, german_word: str, context: Optional[str] = None) -> str:
        """Build the prompt for the AI."""
        prompt = f"""You are a German language teacher helping a student learn vocabulary.

German word: {german_word}"""

        if context:
            prompt += f"\nContext: {context}"

        prompt += """

Please provide the following information in a structured format:

1. TRANSLATION: Provide the English translation(s). If there are multiple meanings, list the most common ones.
2. DEFINITION: Give a brief definition in English (1-2 sentences).
3. EXAMPLE: Create a simple German sentence using this word, with English translation in parentheses.
4. PRONUNCIATION: Provide a simple pronunciation guide using English phonetics.

Format your response exactly as follows:
TRANSLATION: [translation here]
DEFINITION: [definition here]
EXAMPLE: [German sentence] ([English translation])
PRONUNCIATION: [pronunciation guide]

Keep the example sentence simple and practical for beginners."""

        return prompt

    def _parse_response(self, response_text: str) -> Dict:
        """Parse the AI response into structured data."""
        result = {
            'translation': '',
            'definition': '',
            'example': '',
            'pronunciation': ''
        }

        lines = response_text.strip().split('\n')

        for line in lines:
            line = line.strip()
            if line.startswith('TRANSLATION:'):
                result['translation'] = line.replace('TRANSLATION:', '').strip()
            elif line.startswith('DEFINITION:'):
                result['definition'] = line.replace('DEFINITION:', '').strip()
            elif line.startswith('EXAMPLE:'):
                result['example'] = line.replace('EXAMPLE:', '').strip()
            elif line.startswith('PRONUNCIATION:'):
                result['pronunciation'] = line.replace('PRONUNCIATION:', '').strip()

        return result

    def extract_words_from_text(self, text: str) -> list[str]:
        """
        Extract German words from a text that might be worth learning.

        Args:
            text: Text containing German words

        Returns:
            List of German words
        """
        prompt = f"""Extract German words from the following text that would be useful for a German language learner to study.
Focus on nouns, verbs, and adjectives. Exclude very common words like "der", "die", "das", "und", "ist", etc.

Text: {text}

Return only the words, one per line, without any additional explanation or numbering."""

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=512,
                temperature=0.3,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            content = response.content[0].text.strip()
            words = [word.strip() for word in content.split('\n') if word.strip()]
            return words

        except Exception as e:
            print(f"Word extraction failed: {e}")
            return []
