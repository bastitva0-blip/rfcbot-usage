# rfcbot-usage

Counts how the `@rfcbot` commands are used across the rust-lang GitHub organisations, to help decide which rfcbot features a port to triagebot needs.

The results are in [report.md](report.md). The parsed commands, one row per command line, are in [data/commands.csv](data/commands.csv).

## Running it

Needs Python 3 with `requests`, and the GitHub CLI (`gh`) logged in.

```
python collect.py            # search threads, download comments, write data/commands.csv
python collect.py --limit 20 # try it on 20 threads first
python analyze.py            # write report.md
```

Downloads are cached in `data/`, so an interrupted run picks up where it stopped. A full run reads about 4,200 threads and takes one to two hours.

## Files

- `commands.py`: how a comment line is turned into a command, following `src/github/command.rs` in rfcbot-rs
- `collect.py`: finds threads with GitHub search and downloads their comments
- `analyze.py`: builds the tables in `report.md`

The limits of the data are listed at the end of `report.md`.
