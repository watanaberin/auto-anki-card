"""
Anki exporter module for creating Anki-compatible files.
"""
import csv
from pathlib import Path
from typing import List, Dict
from datetime import datetime


class AnkiExporter:
    """Export vocabulary to Anki-compatible formats."""

    def __init__(self, deck_name: str = "German Vocabulary"):
        self.deck_name = deck_name

    def export_to_csv(self, vocabulary: List[Dict], output_path: str) -> str:
        """
        Export vocabulary to CSV format compatible with Anki.

        Anki CSV format:
        Front (German word) | Back (Translation, Definition, Example)

        Args:
            vocabulary: List of vocabulary entries
            output_path: Path to save the CSV file

        Returns:
            Path to the created file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, delimiter=';')

            # Write header (optional, can be removed if Anki doesn't need it)
            # writer.writerow(['Front', 'Back'])

            for entry in vocabulary:
                front = self._format_front(entry)
                back = self._format_back(entry)
                writer.writerow([front, back])

        return str(output_path)

    def _format_front(self, entry: Dict) -> str:
        """Format the front of the card (German word)."""
        word = entry.get('german_word', '')
        pronunciation = entry.get('pronunciation', '')

        if pronunciation:
            return f"{word}\n[{pronunciation}]"
        return word

    def _format_back(self, entry: Dict) -> str:
        """Format the back of the card (Translation, definition, example)."""
        parts = []

        # Translation
        translation = entry.get('translation', '')
        if translation:
            parts.append(f"<b>{translation}</b>")

        # Definition
        definition = entry.get('definition', '')
        if definition:
            parts.append(f"<i>{definition}</i>")

        # Example
        example = entry.get('example', '')
        if example:
            parts.append(f"<br><br>Example:<br>{example}")

        return '<br><br>'.join(parts) if parts else 'No translation available'

    def export_to_text(self, vocabulary: List[Dict], output_path: str) -> str:
        """
        Export vocabulary to a simple text format.

        Args:
            vocabulary: List of vocabulary entries
            output_path: Path to save the text file

        Returns:
            Path to the created file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# {self.deck_name}\n")
            f.write(f"# Exported: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
            f.write(f"# Total words: {len(vocabulary)}\n\n")
            f.write("=" * 80 + "\n\n")

            for i, entry in enumerate(vocabulary, 1):
                f.write(f"{i}. {entry.get('german_word', 'N/A')}\n")
                f.write(f"   Translation: {entry.get('translation', 'N/A')}\n")

                if entry.get('pronunciation'):
                    f.write(f"   Pronunciation: [{entry['pronunciation']}]\n")

                if entry.get('definition'):
                    f.write(f"   Definition: {entry['definition']}\n")

                if entry.get('example'):
                    f.write(f"   Example: {entry['example']}\n")

                if entry.get('source'):
                    f.write(f"   Source: {entry['source']}\n")

                f.write(f"   Added: {entry.get('date_added', 'N/A')}\n")
                f.write("\n" + "-" * 80 + "\n\n")

        return str(output_path)

    def create_anki_import_instructions(self) -> str:
        """Return instructions for importing into Anki."""
        return """
=== How to Import into Anki ===

1. Open Anki
2. Click 'File' → 'Import'
3. Select the generated CSV file
4. In the import dialog:
   - Field separator: Semicolon
   - Field 1 → Front
   - Field 2 → Back
   - Check 'Allow HTML in fields'
5. Choose your deck or create a new one
6. Click 'Import'

Done! Your German vocabulary cards are now in Anki.

Note: The front of each card shows the German word.
The back shows the English translation, definition, and an example sentence.
"""
