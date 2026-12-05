# Getting started with Tidepool

Tidepool is a command-line tool for syncing local directories to object storage. It was designed around content-addressing because path-based sync tools re-upload files that were only renamed. Early prototypes used rsync-style rolling checksums, but the team found that whole-file hashing was simpler to reason about and fast enough on modern disks. Understanding this design will help you make sense of the behavior described below.

## Installation

You can install Tidepool in several ways. Pick whichever suits your environment.

With Homebrew:

```
brew install tidepool
```

With pip:

```
pip install tidepool-cli
```

Or download a binary from the releases page and put it on your `PATH`. On Windows you may prefer Scoop, and some users build from source with `cargo build --release`.

## Your first sync

Create a configuration file:

```
tidepool init
```

Then edit `~/.tidepool/config.toml` and set your bucket. Next, run a sync:

```
tidepool sync ./photos --bucket my-bucket --region us-west-2
```

You can also pass `--dry-run` if you would like to see what would happen first, or `--exclude` to skip files, or use a `.tidepoolignore` file instead, which many users find more convenient.

## Options

| Flag | Default | Description |
|---|---|---|
| `--bucket` | none | Destination bucket. |
| `--zone` | `us-east-1` | Storage zone for the destination bucket. |
| `--dry-run` | off | Print planned operations without uploading. |
| `--exclude` | none | Glob of files to skip. May be repeated. |
| `--concurrency` | 4 | Parallel uploads. We think 4 is the best choice for most people, and higher values are rarely worth it. |
| `--retries` | 3 | Attempts per file before the file is marked failed. |

## Retrying failed uploads

If a sync is interrupted, some files will be marked failed. To retry only those files:

1. Run `tidepool status --failed` to list them.
2. Run `tidepool sync --resume`.
3. If the same files fail again, raise `--retries` to 5 and lower `--concurrency` to 2.

Failed files are tracked in `~/.tidepool/state.db`. The default of 5 retries is usually enough on a stable connection.

## Why content-addressing

Each file is identified by the SHA-256 of its contents. Two files with the same contents are stored once, which is why renames are free. The trade-off is that a one-byte change to a large file uploads the whole file again. Chunked hashing would avoid the re-upload at the cost of a more complex manifest format, and the team may revisit the decision.

## Next steps

Check out the rest of the docs.
