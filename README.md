# Text Analyzer

A command-line tool written in Python that analyzes a text file: it counts words and sentences, finds the most frequent words, and computes the average word length.

## Features

- Total and unique word count
- Rough sentence count
- Most common words (`--top`), with an option to skip short words (`--min-length`)
- Average word length
- Unit tests with `pytest`

## Requirements

- Python 3.8 or newer
- `pytest` (only for running the tests)

## Usage

```
python analyzer.py sample.txt
python analyzer.py sample.txt --top 5 --min-length 3
```

Example output:

```
Total words:        32
Unique words:       19
Sentences:          4
Avg word length:    3.84

Most common words:
  the             7
  ...
```

## Running the tests

```
pip install pytest
pytest
```

## Limitations

- Only English letters are counted as words (Persian or other scripts are ignored)
- Sentence counting is approximate (abbreviations like "Dr." count as sentence ends)

## Possible improvements

- Stop-word list (ignore "the", "is", "of")
- Support for other languages
- Export results to JSON or CSV

## License

MIT