# Project Structure

```
auto-anki-card/
│
├── README.md                   # Main documentation
├── QUICKSTART.md               # Quick start guide
├── LICENSE                     # MIT License
├── PROJECT_STRUCTURE.md        # This file
│
├── requirements.txt            # Python dependencies
├── config.yaml                 # Application configuration
├── .env.example                # Example environment variables
├── .gitignore                  # Git ignore rules
├── run.sh                      # Convenience script to run the app
│
├── src/                        # Source code
│   ├── main.py                 # CLI entry point
│   ├── vocabulary.py           # Vocabulary management
│   ├── ai_agent.py             # AI integration (Claude)
│   ├── anki_exporter.py        # Anki export functionality
│   └── config.py               # Configuration management
│
├── data/                       # Data storage
│   └── vocabulary.json         # Vocabulary database (created at runtime)
│
├── examples/                   # Example files
│   └── sample_text.txt         # Sample German text for testing
│
└── tests/                      # Test suite
    └── test_vocabulary.py      # Vocabulary module tests
```

## Module Overview

### `main.py`
Command-line interface with the following commands:
- `add` - Add a single word
- `add-text` - Extract and add words from text
- `add-file` - Add words from a file
- `export` - Export to Anki format
- `list` - List all vocabulary
- `show` - Show detailed word information
- `stats` - Display statistics
- `delete` - Delete a word

### `vocabulary.py`
Core vocabulary management:
- Storage in JSON format
- CRUD operations
- Search functionality
- Statistics tracking

### `ai_agent.py`
AI-powered enrichment using Claude:
- Generate translations
- Create definitions
- Produce example sentences
- Provide pronunciation guides
- Extract words from text

### `anki_exporter.py`
Export functionality:
- CSV format (Anki-compatible)
- Text format (human-readable)
- HTML formatting for rich cards

### `config.py`
Configuration management:
- YAML-based configuration
- Default settings
- Easy customization

## Data Format

### vocabulary.json
```json
[
  {
    "german_word": "Schmetterling",
    "translation": "butterfly",
    "definition": "A flying insect with colorful wings",
    "example": "Der Schmetterling fliegt. (The butterfly flies.)",
    "pronunciation": "SHMET-ter-ling",
    "source": "manual",
    "date_added": "2025-11-13T12:00:00",
    "review_count": 0
  }
]
```

### Anki CSV Format
```
Front;Back
Schmetterling [SHMET-ter-ling];<b>butterfly</b><br><br><i>A flying insect...</i><br><br>Example:<br>Der Schmetterling fliegt...
```

## Workflow

1. **Collection Phase**
   - User encounters German words
   - Adds via CLI (manually or from text)
   - AI enriches with translations and examples

2. **Storage Phase**
   - Words stored in JSON format
   - Metadata tracked (source, date, etc.)
   - Duplicates prevented

3. **Export Phase**
   - Generate Anki-compatible CSV
   - Include all enriched data
   - Ready for import

4. **Review Phase**
   - Import into Anki
   - Daily review and learning
   - Track progress

## Technology Stack

- **Python 3.8+**: Core language
- **Click**: CLI framework
- **Anthropic SDK**: AI integration
- **PyYAML**: Configuration
- **Pandas**: Data export
- **python-dotenv**: Environment management

## Future Enhancements

Possible improvements:
- [ ] Direct Anki integration (AnkiConnect)
- [ ] Web interface
- [ ] Audio pronunciation
- [ ] Image support
- [ ] Multiple language support
- [ ] Spaced repetition tracking
- [ ] Progress analytics
- [ ] Mobile app
- [ ] Browser extension
- [ ] Automated text extraction from PDFs
