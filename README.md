# Auto Anki Card - German Learning Tool

A Python application that helps you collect German vocabulary from various sources and automatically creates Anki flashcards with AI-generated definitions and example sentences.

## Features

- 📝 **Easy Input**: Add words manually, from text, or bulk import
- 🤖 **AI-Powered**: Automatic translations, definitions, and example sentences
- 📚 **Anki Export**: Generate CSV files ready for Anki import
- 💾 **Local Storage**: Keep track of all your vocabulary in JSON format
- 🎯 **Simple CLI**: Easy-to-use command-line interface

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd auto-anki-card

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Add a single word
```bash
python src/main.py add "Schmetterling"
```

### Add multiple words from text
```bash
python src/main.py add-text "Ich lerne Deutsch. Das ist wunderbar!"
```

### Add words from a file
```bash
python src/main.py add-file words.txt
```

### Export to Anki
```bash
python src/main.py export --output my_german_cards.csv
```

### List all vocabulary
```bash
python src/main.py list
```

## Anki Import Instructions

1. Open Anki
2. Click "File" → "Import"
3. Select the generated CSV file
4. Map fields: Front (German word), Back (Translation + Example)
5. Click "Import"

## Configuration

Edit `config.yaml` to customize:
- AI model settings
- Export format preferences
- Data storage location

## Data Storage

All vocabulary is stored in `data/vocabulary.json` in a structured format that includes:
- German word
- English translation
- Definition
- Example sentence
- Source
- Date added

## Requirements

- Python 3.8+
- Internet connection (for AI features)
