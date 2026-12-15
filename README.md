# Ticket Phrase Shifts

Which complaints became more common after a release? Rank changes in the
share of tickets containing each word pair, even when batch sizes differ.
Use the shortlist to choose examples for human review.

## Quick start

Download or clone this repository and open its root with Python 3.10+
installed. Only the standard library is required. No credentials or services.

    python shifts.py examples/before.txt examples/after.txt
    python shifts.py examples/before.txt examples/after.txt --minimum 1 --limit 5

The first command prints JSON. In these synthetic batches late delivery
rises from 1/4 to 3/3 (+75 percentage points) and missing invoice drops
from 2/4 to 0/3 (−50 points). The tickets array gives denominators in
input order. Each shifts entry includes raw before and after counts.

## Method

Supply UTF-8 files with one ticket per line. Remove headers and duplicates.
Blank lines are skipped. Single words still contribute to the denominator.
In shifts.py, phrases applies NFKC and case folding, splits at . ! ? ; 。！？
and pairs adjacent alphanumeric runs within each segment. Other punctuation
acts like whitespace. summarize streams lines and counts each pair once per
ticket. compare ranks by absolute difference of shares, breaking ties by
phrase. Unchanged pairs are omitted. Set positive --minimum for combined
ticket support (default 2) and --limit for maximum results (default 10).
Invalid input exits 2. Empty results are successful.

## Checks and limits

    python -m unittest discover -s tests -v

tests covers counting and ranking. examples contains the demonstration.
Redact exports first because phrases can contain personal information.
Memory grows with vocabulary. The tokenizer works best with spaced words.
Negation, templates and shifts in customer mix can distort interpretation.
These changes do not establish causality or significance. Future work could
add uncertainty estimates and locale-aware tokenization.

See [FAQ](faq.md), [contributing](CONTRIBUTING.md) and [MIT license](LICENSE).
