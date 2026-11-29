# log-template-miner

Mine the templates hidden in a log file: cluster similar lines and
generalize the token positions where they differ. Numbers, IPs, UUIDs,
hex strings, and dates normalize to `<*>` first, so
"user 42 logged in" and "user 97 logged in" collapse to one template
with a count - the shape logs take before you can alert on them.

Pure Python 3.10+, zero dependencies.

## Usage

```bash
PYTHONPATH=src python3 -m logmine.cli app.log --min-count 5
```

```
     3  user <*> logged in
     2  payment <*> failed
     1  connection reset by peer
```

`--json` adds per-template examples and a specificity score (fraction
of fixed positions; high specificity = well-defined event, low = the
cluster is probably several events merged). Library API:
`mine_templates(lines)`.

## Honest limits

- Grouping is by (token count, first token): two events that share
  both AND differ only mid-line merge into one template even when they
  are semantically different. Check low-specificity templates by hand.
- Conversely, one event logged with variable argument counts (optional
  fields at the end) splits into several templates - this algorithm
  does not do Drain's tree-based merging.
- Variable detection is pattern-based; free-text tokens that happen to
  vary (usernames like "alice") only generalize when lines otherwise
  align - they are not pre-normalized.
- Multi-line log entries (stack traces) are treated as independent
  lines; join them first if you need them as one event.
- No streaming mode: the file is processed in one pass in memory.

## Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```

8 tests: variable-shape normalization (numbers, IPs, UUIDs, hex,
dates), word preservation, collapse/generalization behavior, length
separation, specificity, example capping, blank-line handling.
