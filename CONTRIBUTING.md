# Contributing to AIRL

A useful contribution starts with a decision that two readers could reasonably make differently. Use the [scenario form](https://github.com/LeonardSEO/AIRL/issues/new?template=scenario.yml) for public questions. Explain the facts, draft, clause and competing readings. Avoid client material and requests for individual legal advice.

## Local checks

With Git and Python 3.10+ installed, run these commands from the repository root.

```sh
python3 airl.py demo
python3 airl.py check .
python3 -m unittest discover -s tests -v
```

Use disposable directories for write tests. No network access or credentials are needed to run the test suite.

## Pull requests

1. Branch from main. Limit the change to one question or reproducible issue.
2. Include an example, the expected result and the exact command used to check it. For policy changes explain how existing users would be affected.
3. Keep the four texts aligned outside section 3. Preserve published draft text. Propose a new draft and distinct reference for a change in meaning, and update the CLI, policies, examples and tests together.
4. Submit a pull request with your test results. Confirm you can contribute the material under the repository license, including the reuse permission for license instruments.

Review is best effort. Report security issues through [the private route](SECURITY.md).

## Website

GitHub Pages serves the static files under `docs/`. Run `python3 build_site.py` after updating the templates or policy generator. Preview locally with `python3 -m http.server 8000 -b 127.0.0.1 -d docs`. Exercise all four downloads and verify each pair with `python3 airl.py check DIRECTORY --variant NAME`.
