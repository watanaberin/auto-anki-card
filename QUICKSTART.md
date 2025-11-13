# Quick Start Guide

Get started with Auto Anki Card in 5 minutes!

## 1. Setup

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Set Your API Key
Create a `.env` file in the project root:
```bash
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=your_actual_api_key_here
```

Get your API key from: https://console.anthropic.com/

## 2. Add Your First Word

```bash
cd src
python main.py add "Schmetterling"
```

This will:
- Add the word to your vocabulary
- Use AI to generate translation, definition, and example
- Store it in `data/vocabulary.json`

## 3. Add Words from Text

Try the sample text:
```bash
python main.py add-file ../examples/sample_text.txt
```

Or add words directly from a string:
```bash
python main.py add-text "Das Wetter ist heute wunderbar und sonnig!"
```

## 4. View Your Vocabulary

List all words:
```bash
python main.py list
```

Show detailed info about a specific word:
```bash
python main.py show Schmetterling
```

Get statistics:
```bash
python main.py stats
```

## 5. Export to Anki

Create a CSV file for Anki import:
```bash
python main.py export --output ../output/my_german_cards.csv
```

## 6. Import into Anki

1. Open Anki
2. File → Import
3. Select the CSV file
4. Configure:
   - **Field separator**: Semicolon
   - **Field 1** → Front
   - **Field 2** → Back
   - Check **"Allow HTML in fields"**
5. Import!

## Tips

### Skip AI for Quick Adds
```bash
python main.py add "Haus" --no-ai
```

### Add Source Information
```bash
python main.py add "lernen" --source "German Class Chapter 3"
```

### Search Your Vocabulary
```bash
python main.py list --search "Wetter"
```

### Export as Text (Human-Readable)
```bash
python main.py export --format text --output vocabulary.txt
```

## Common Workflow

1. **Daily Learning**: Collect words as you encounter them
   ```bash
   python main.py add "Frühstück"
   python main.py add "Kaffee"
   ```

2. **From Reading**: Process text from articles, books, etc.
   ```bash
   python main.py add-text "Your German text here..."
   ```

3. **Weekly Export**: Create Anki cards for review
   ```bash
   python main.py export
   ```

4. **Import to Anki**: Add new cards to your deck

## Need Help?

```bash
python main.py --help
python main.py add --help  # Help for specific commands
```

## Troubleshooting

**API Key Error?**
- Make sure your `.env` file exists and has the correct key
- Check: `cat ../.env`

**Module Not Found?**
- Install dependencies: `pip install -r ../requirements.txt`
- Make sure you're in the `src/` directory

**Word Already Exists?**
- Use `python main.py show <word>` to see existing entry
- Delete with `python main.py delete <word>` if needed

Enjoy learning German! 🇩🇪
