# FAQ

## 1. What is this tool?

An offline comparison of adjacent word pairs in two support exports.

## 2. Why compare shares?

A busy week may have more complaints even when the proportion stays constant.

## 3. When should I use it?

Before a QA review, shortlist phrases for manual investigation.

## 4. What does it rank?

Both increases and decreases by absolute percentage point movement.

## 5. Which language runs it?

Python executes shifts.py directly.

## 6. Which NLP stack is required?

Unicode normalization, re and Counter provide the entire pipeline without a model.

## 7. What resources are needed?

Python 3.10+ and memory for the distinct pairs and longest ticket.

## 8. How do I install it?

Download the repository and open its root. No pip step is needed.

## 9. How do I suppress rare pairs?

Raise --minimum to require more combined ticket appearances.

## 10. How do I run the demo?

Run python shifts.py examples/before.txt examples/after.txt.

## 11. Where are the fixtures?

examples contains two text batches and tests contains regression cases.

## 12. Does repetition inflate counts?

A per-line set limits each pair to one vote per ticket.

## 13. What input is valid?

Use UTF-8 plain text with one ticket per line in each file.

## 14. What does change_pp represent?

After share minus before share multiplied by 100. Negative values indicate declines.

## 15. How do I get a longer shortlist?

Use --limit 30 to include up to thirty changed pairs.

## 16. What happens on invalid input?

The CLI writes a diagnostic to stderr and exits with code 2.

## 17. Why is the result empty?

Pairs may have equal shares or insufficient combined support.

## 18. How can I debug unexpected counts?

Check line breaks and duplicate exports, then repeat with --minimum 1.

## 19. How do I run tests?

Run python -m unittest discover -s tests -v at the root.

## 20. How can I contribute?

Submit a synthetic ticket and expected pair set with tokenizer changes.

## 21. Which languages are difficult?

Scripts without spaces or with combining marks may need language-specific segmentation.

## 22. Can it drive production alerts?

Use it for exploration until thresholds are validated against historical incidents.

## 23. What might come next?

Confidence intervals could help reviewers interpret small samples.

## 24. Can reports leak sensitive data?

Yes, adjacent words can reveal names. Redact inputs and restrict JSON access.

## 25. Where are the calculation details?

Read the README method section and compare in shifts.py.
