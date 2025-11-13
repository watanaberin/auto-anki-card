#!/usr/bin/env python3
"""
Auto Anki Card - Main CLI interface
"""
import os
import sys
import click
from pathlib import Path
from dotenv import load_dotenv

from vocabulary import VocabularyManager
from ai_agent import AIAgent
from anki_exporter import AnkiExporter
from config import Config


# Load environment variables
load_dotenv()


@click.group()
@click.version_option(version='1.0.0')
def cli():
    """Auto Anki Card - German Learning Tool

    Collect German vocabulary and create Anki flashcards with AI assistance.
    """
    pass


@cli.command()
@click.argument('word')
@click.option('--source', '-s', default='manual', help='Source of the word')
@click.option('--no-ai', is_flag=True, help='Skip AI enrichment')
def add(word, source, no_ai):
    """Add a single German word to your vocabulary."""
    config = Config()
    vocab_manager = VocabularyManager(config.get('storage.vocabulary_file'))

    click.echo(f"Adding word: {word}")

    # Check if word already exists
    if vocab_manager.word_exists(word):
        click.echo(f"⚠️  Word '{word}' already exists in vocabulary.", err=True)
        return

    word_data = {
        'german_word': word,
        'source': source
    }

    # AI enrichment
    if not no_ai:
        try:
            click.echo("🤖 Getting AI enrichment...")
            ai_agent = AIAgent(model=config.get('ai.model'))
            enrichment = ai_agent.enrich_word(word)
            word_data.update(enrichment)

            click.echo(f"   Translation: {enrichment.get('translation', 'N/A')}")
            click.echo(f"   Example: {enrichment.get('example', 'N/A')[:60]}...")
        except Exception as e:
            click.echo(f"⚠️  AI enrichment failed: {e}", err=True)
            click.echo("   Adding word without AI data...")

    # Add to vocabulary
    vocab_manager.add_word(word_data)
    click.echo(f"✓ Added '{word}' to vocabulary")


@cli.command()
@click.argument('text')
@click.option('--source', '-s', default='text-input', help='Source description')
def add_text(text, source):
    """Extract and add German words from text."""
    config = Config()
    vocab_manager = VocabularyManager(config.get('storage.vocabulary_file'))

    click.echo("🔍 Extracting German words from text...")

    try:
        ai_agent = AIAgent(model=config.get('ai.model'))
        words = ai_agent.extract_words_from_text(text)

        if not words:
            click.echo("No words found to add.")
            return

        click.echo(f"Found {len(words)} words: {', '.join(words)}")

        added_count = 0
        skipped_count = 0

        with click.progressbar(words, label='Processing words') as bar:
            for word in bar:
                if vocab_manager.word_exists(word):
                    skipped_count += 1
                    continue

                word_data = {
                    'german_word': word,
                    'source': source
                }

                # AI enrichment
                try:
                    enrichment = ai_agent.enrich_word(word, context=text)
                    word_data.update(enrichment)
                except:
                    pass

                vocab_manager.add_word(word_data)
                added_count += 1

        click.echo(f"✓ Added {added_count} new words")
        if skipped_count > 0:
            click.echo(f"  Skipped {skipped_count} words (already in vocabulary)")

    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--source', '-s', help='Source description (defaults to filename)')
def add_file(file_path, source):
    """Add German words from a text file."""
    file_path = Path(file_path)

    if source is None:
        source = f"file:{file_path.name}"

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()

        click.echo(f"📄 Reading from: {file_path}")

        # Use the add-text functionality
        ctx = click.get_current_context()
        ctx.invoke(add_text, text=text, source=source)

    except Exception as e:
        click.echo(f"❌ Error reading file: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option('--output', '-o', default='output/german_vocabulary.csv',
              help='Output file path')
@click.option('--format', '-f', type=click.Choice(['csv', 'text']),
              default='csv', help='Export format')
def export(output, format):
    """Export vocabulary to Anki-compatible format."""
    config = Config()
    vocab_manager = VocabularyManager(config.get('storage.vocabulary_file'))
    vocabulary = vocab_manager.get_all_words()

    if not vocabulary:
        click.echo("No vocabulary to export. Add some words first!", err=True)
        return

    click.echo(f"📦 Exporting {len(vocabulary)} words...")

    exporter = AnkiExporter(config.get('export.anki_deck_name'))

    try:
        if format == 'csv':
            output_path = exporter.export_to_csv(vocabulary, output)
            click.echo(f"✓ Exported to: {output_path}")
            click.echo("\n" + exporter.create_anki_import_instructions())
        else:
            output_path = exporter.export_to_text(vocabulary, output)
            click.echo(f"✓ Exported to: {output_path}")

    except Exception as e:
        click.echo(f"❌ Export failed: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option('--search', '-s', help='Search for words')
@click.option('--limit', '-l', type=int, help='Limit number of results')
def list(search, limit):
    """List all vocabulary words."""
    config = Config()
    vocab_manager = VocabularyManager(config.get('storage.vocabulary_file'))

    if search:
        vocabulary = vocab_manager.search_words(search)
        click.echo(f"Search results for '{search}':")
    else:
        vocabulary = vocab_manager.get_all_words()
        click.echo("All vocabulary:")

    if not vocabulary:
        click.echo("  (empty)")
        return

    # Apply limit
    if limit:
        vocabulary = vocabulary[:limit]

    click.echo(f"  Total: {len(vocabulary)} words\n")

    for i, entry in enumerate(vocabulary, 1):
        word = entry.get('german_word', 'N/A')
        translation = entry.get('translation', 'N/A')
        source = entry.get('source', 'N/A')

        click.echo(f"{i}. {word}")
        click.echo(f"   → {translation}")
        click.echo(f"   Source: {source}")

        if entry.get('example'):
            example = entry['example'][:80] + '...' if len(entry.get('example', '')) > 80 else entry.get('example')
            click.echo(f"   Example: {example}")

        click.echo()


@cli.command()
def stats():
    """Show vocabulary statistics."""
    config = Config()
    vocab_manager = VocabularyManager(config.get('storage.vocabulary_file'))
    statistics = vocab_manager.get_statistics()

    click.echo("📊 Vocabulary Statistics")
    click.echo("=" * 40)
    click.echo(f"Total words: {statistics['total_words']}")
    click.echo(f"Words with examples: {statistics['words_with_examples']}")
    click.echo(f"Words with pronunciation: {statistics['words_with_pronunciation']}")
    click.echo(f"\nSources: {', '.join(statistics['sources'])}")


@cli.command()
@click.argument('word')
@click.confirmation_option(prompt='Are you sure you want to delete this word?')
def delete(word):
    """Delete a word from vocabulary."""
    config = Config()
    vocab_manager = VocabularyManager(config.get('storage.vocabulary_file'))

    if vocab_manager.delete_word(word):
        click.echo(f"✓ Deleted '{word}'")
    else:
        click.echo(f"❌ Word '{word}' not found", err=True)


@cli.command()
@click.argument('word')
def show(word):
    """Show detailed information about a word."""
    config = Config()
    vocab_manager = VocabularyManager(config.get('storage.vocabulary_file'))
    entry = vocab_manager.get_word(word)

    if not entry:
        click.echo(f"❌ Word '{word}' not found", err=True)
        return

    click.echo("\n" + "=" * 60)
    click.echo(f"German: {entry.get('german_word', 'N/A')}")
    if entry.get('pronunciation'):
        click.echo(f"Pronunciation: [{entry['pronunciation']}]")
    click.echo("-" * 60)
    click.echo(f"Translation: {entry.get('translation', 'N/A')}")
    click.echo(f"Definition: {entry.get('definition', 'N/A')}")
    if entry.get('example'):
        click.echo(f"\nExample:\n  {entry['example']}")
    click.echo("-" * 60)
    click.echo(f"Source: {entry.get('source', 'N/A')}")
    click.echo(f"Added: {entry.get('date_added', 'N/A')}")
    click.echo("=" * 60 + "\n")


if __name__ == '__main__':
    cli()
