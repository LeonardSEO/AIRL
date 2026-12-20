# Offline CLI

Run from the AIRL checkout with Python 3.10 or later. On Windows, use `py -3` if needed. No dependency installation. Git is required for replacements.

## Preview a variant

```sh
python3 airl.py demo
python3 airl.py demo --variant attribution
```

Choices are `open` (default), `notrain`, `commercial` and `attribution`. Open requires a qualifying model release and credit. Attribution allows a closed model with public credit.

## Try a disposable project

The following POSIX shell commands create a fresh temporary directory and write two files there.

```sh
project=$(mktemp -d) || exit 1
python3 airl.py apply "$project" --year 2026 --holder "Example Authors"
python3 airl.py apply "$project" --year 2026 --holder "Example Authors" --write --confirm-rights
python3 airl.py check "$project"
```

The last line should print `OK  AIRL-Open-1.0-draft.2  LICENSE + airl.json`. The check compares a single copyright notice, the template and canonical JSON, allowing CRLF line endings. It does not check copyright ownership, project metadata, dependencies or actual compliance.

## Replacing MIT or MITNC

Use a clean checkout and a branch. Review all contributors and third-party material before confirming. For a preview, run one of these commands with an existing path.

```sh
python3 airl.py apply ../my-project --replace MIT
python3 airl.py apply ../my-project --replace MITNC-1.0
```

After reviewing, repeat your chosen command with `--write --confirm-rights`. The tool recognizes only specific plain single-notice MIT and MITNC-1.0 templates. It retains the existing copyright line. Replacement requires an unchanged tracked `LICENSE` at the Git root. Nonstandard wording, mixed grants, extra root license files, existing policy files or multiple notices need manual treatment. Do not remove other notices to satisfy a check.

Only `LICENSE` and `airl.json` are written. No commits, pushes, package updates or network requests are made. Use a trusted local directory with no concurrent writers. Inspect both files, including untracked files, before committing. For migration, Git keeps the previous tracked license at HEAD. If interrupted, inspect both paths before retrying.

## Before publishing

Review package metadata, lockfile root entries, plugin directories, source headers, distribution archives, website terms and README badges. Leave dependency notices intact. Document the first covered revision and preserve existing releases. See [metadata](metadata.md) and [limits](limits.md).

## Run directly from GitHub

These commands fetch the package from GitHub. No npm or PyPI registry release is required. The first run needs network access. Review the referenced code before installing. The Node launcher calls Python, so it needs Python 3.10+ as well as Node 18+ and Git.

```sh
npx github:LeonardSEO/AIRL demo
uvx --from git+https://github.com/LeonardSEO/AIRL airl demo
```

For reproducible checks, pin the CLI to the reviewed revision. Run these from your target repository.

```sh
npx https://codeload.github.com/LeonardSEO/AIRL/tar.gz/e85065216184de3c7375034fa0bc17a7952bd6ae check . --variant open
uvx --from git+https://github.com/LeonardSEO/AIRL@e85065216184de3c7375034fa0bc17a7952bd6ae airl check . --variant open
```

Replace `demo` with `apply . --year 2026 --holder "Example Authors"` to preview. The CLI accepts `--variant open`, `commercial`, `attribution` or `notrain`. Without a requested variant, the CLI check accepts any current canonical pair. The GitHub Action defaults to Open.

Open Draft 1 stays available at [its original revision](https://github.com/LeonardSEO/AIRL/tree/fcc521f7ddead0f076c30bc7dddc9a6ff0e6303d). To migrate manually, first confirm rights. Compare section 3.4, preserve the original notices, change both the license and policy together and document the first covered commit. The installer refuses to overwrite an existing policy.
