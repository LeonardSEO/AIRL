![AIRL-Open — Build freely. Train reciprocally.](assets/header.png)

[![AIRL Open Draft 2](badges/AIRL-Open-1.0-draft.2.svg)](LICENSE)  **Public draft 2**  ·  [Get AIRL-Open](https://leonardseo.github.io/AIRL/#choose)  ·  [License](LICENSE)  ·  [GitHub Action](#check-pull-requests)  ·  [Nederlands](docs/nl.md)

# AIRL-Open

**Build freely. Train reciprocally.**

You can sell a closed-source app built with my code. If you train on my code under AIRL-Open, let me run the model too.

The **AI Reciprocity License** allows commercial software, coding agents and retrieval. Model trainers must publish a usable model and give credit, or obtain separate permission first. The same offer applies to everyone.

[**Create your LICENSE and airl.json →**](https://leonardseo.github.io/AIRL/#choose) · [Explore publication deadlines](https://leonardseo.github.io/AIRL/#dates)

## One library, three uses

Imagine you publish a small PDF parser.

| Someone uses your parser to… | Under AIRL-Open |
| --- | --- |
| Sell an accounting app | **Yes.** Keep the app private. Include the notices when distributing the parser. |
| Answer questions about invoices with a fixed model | **Yes.** Retrieval and embeddings are allowed. |
| Train a model to write better parsers | **Share the model** and credit the project, or negotiate separate rights first. |

**Can the people who wrote the code run the model it helped train?** The same test applies to a solo developer and a large AI lab.

> **For review.** AIRL is a source-available license proposal. It has no OSI approval or official SPDX listing. It cannot revoke earlier grants or override statutory exceptions. [Read the practical limits](docs/limits.md) before adopting it.

## Try it locally

Run either command directly from GitHub. With uv and Git, use

```sh
uvx --from git+https://github.com/LeonardSEO/AIRL airl demo
```

With Node.js 18+, Git and Python 3.10+, use

```sh
npx github:LeonardSEO/AIRL demo
```

### Offline use after cloning

Git and Python 3.10+ are enough. The CLI runs offline after cloning. No account, API key or packages required.

```sh
git clone --depth 1 https://github.com/LeonardSEO/AIRL.git && cd AIRL && python3 airl.py demo
```

[![CLI comparison of Open and Attribution using the same four scenarios](assets/demo.gif)](docs/cli.md)

The demo displays policy summaries. It does not inspect a model or determine your legal rights.

## What comes back?

Under **Open**, publish the version you actually trained. A demo, API key or smaller substitute cannot stand in for it.

1. **A working model.** Downloadable parameters, configuration, tokenizer where needed and instructions to run it.
2. **A way to build on it.** Training and preprocessing code, settings, and enough information about the data to build a substantially equivalent system. Raw datasets can stay private.
3. **A record of credit.** A searchable list connecting each project and revision to the model. [See a sample record](examples/model-credit.json).

Publish before deployment or external supply, and no later than **90 days** after the first update using the work. Maintain access for at least three years and throughout deployment or supply. [Section 3](licenses/AIRL-Open-1.0-draft.2.txt) covers adapters, ongoing training and discarded experiments.

### Long training runs

Release the latest usable checkpoint every 90 days. The final model is due **within 30 days of completion or by the next 90-day boundary**, whichever comes first. Always publish the actual version before deploying or supplying it. The clock starts at the first parameter update using the work.

| Day 90 | Day 180 | Day 200 | Day 230 |
| --- | --- | --- | --- |
| First checkpoint | Second checkpoint | Example run ends | Latest final release |

[Draft 1 remains available](https://github.com/LeonardSEO/AIRL/tree/fcc521f7ddead0f076c30bc7dddc9a6ff0e6303d). Draft 2 has a distinct identifier and leaves prior grants intact.

## Put it in a repository

**By hand** — Copy the [Open template](licenses/AIRL-Open-1.0-draft.2.txt) to `LICENSE`, fill in the year and rights holder, then copy its [matching policy](policies/AIRL-Open-1.0-draft.2.json) to `airl.json`. Keep third-party notices. For another variant, use the matching pair from [licenses](licenses/) and [policies](policies/).

**With the CLI** — Preview a change to an existing directory. The command below writes nothing.

```sh
python3 airl.py apply ../my-project --variant open --year 2026 --holder "Your Name"
```

[Installation, explicit write flags and MIT migration](docs/cli.md) · [Badge and package metadata](docs/metadata.md)

## Check pull requests

Add this workflow to `.github/workflows/license.yml`. It checks that the two root files match the selected variant and canonical text. The check cannot verify model releases, ownership or actual training practices.

```yaml
name: License
on: [push, pull_request]
permissions:
  contents: read
jobs:
  license:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          persist-credentials: false
      - uses: LeonardSEO/AIRL@e85065216184de3c7375034fa0bc17a7952bd6ae
        with:
          variant: open
          directory: .
```

The [action](action.yml) defaults to Open Draft 2 and requires Bash and Python 3.10+. Pin the commit you reviewed. For a Draft 1 Open project, use the [archived checker](https://github.com/LeonardSEO/AIRL/tree/fcc521f7ddead0f076c30bc7dddc9a6ff0e6303d) until you decide to migrate.

## Choose a variant

Start with **AIRL-Open**. Pick a different variant only if you want a different training condition. All four allow personal use, commercial software, proprietary apps, coding tools, inference, retrieval and fixed-model embeddings. The training condition changes.

| License | What a trainer must do |
| --- | --- |
| [![Open](badges/AIRL-Open-1.0-draft.2.svg)](licenses/AIRL-Open-1.0-draft.2.txt) | Publish a usable model and credit, even for commercial training. |
| [![NoTrain](badges/AIRL-NoTrain-1.0.svg)](licenses/AIRL-NoTrain-1.0.txt) | Obtain permission before any training. |
| [![Commercial](badges/AIRL-Commercial-1.0.svg)](licenses/AIRL-Commercial-1.0.txt) | Obtain permission for commercial training. Noncommercial training may stay private. |
| [![Attribution](badges/AIRL-Attribution-1.0.svg)](licenses/AIRL-Attribution-1.0.txt) | Publish credit. The model may stay private. |

A rights holder can negotiate [separate paid terms](examples/permission-request.md). AIRL sets no fee. [Compare real-world cases](docs/scenarios.md) · [Design references](docs/limits.md#design-references)

## Help test the wording

**If a lab publishes an adapter but the base model is paywalled, has it given anything back?** Under this draft the answer is no. Anyone should be able to reconstruct and use the trained model.

[Bring a harder case](https://github.com/LeonardSEO/AIRL/issues/new?template=scenario.yml). Include the clause, what changed during training and what the public can actually download. [Contributing guide](CONTRIBUTING.md)

---

This repository uses [AIRL-Open 1.0, public draft 2](LICENSE). Anyone may copy and apply the license instruments under the reuse permission at the end of each text. The English terms control. Summaries, badges and JSON are informational.
