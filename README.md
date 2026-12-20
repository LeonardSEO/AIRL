![AIRL — AI Reciprocity License. Train on it? Share the model.](assets/header.png)

[![AIRL Open 1.0](badges/AIRL-Open-1.0.svg)](LICENSE)  **Public draft 1**  ·  [Read the terms](LICENSE)  ·  [Choose a variant](#choose-a-variant)  ·  [Try the CLI](#try-it-locally)  ·  [Nederlands](docs/nl.md)

**Can I let people sell closed-source apps built with my code and still ask model trainers to give something back?**

That is the deal [AIRL-Open](LICENSE) offers. Ship your app, charge for it, use a coding agent. If you train on the covered code under this license, give people a model they can actually run, study, change and share. For a closed model, get separate permission first.

## One library, three uses

Imagine you publish a small PDF parser.

| Someone uses your parser to… | Under AIRL-Open |
| --- | --- |
| Sell an accounting app | **Yes.** Keep the app private. Include the notices when distributing the parser. |
| Answer questions about invoices with a fixed model | **Yes.** Retrieval and embeddings are allowed. |
| Train a model to write better parsers | **Share the model** and credit the project, or negotiate separate rights first. |

A solo developer and a large AI lab get the same offer. The test is simple. **Can the people who wrote the code run the model it helped train?**

> **For review.** AIRL is a source-available license proposal. It has no OSI approval or official SPDX listing. It cannot revoke earlier grants or override statutory exceptions. [Read the practical limits](docs/limits.md) before adopting it.

## What comes back?

Under **Open**, publish the version you actually trained. A demo, API key or smaller substitute cannot stand in for it.

1. **A working model.** Downloadable parameters, configuration, tokenizer where needed and instructions to run it.
2. **A way to build on it.** Training and preprocessing code, settings, and enough information about the data to build a substantially equivalent system. Raw datasets can stay private.
3. **A record of credit.** A searchable list connecting each project and revision to the model. [See a sample record](examples/model-credit.json).

Publish before deployment or external supply, and no later than **90 days** after the first update using the work. Maintain access for at least three years and throughout deployment or supply. [Section 3](licenses/AIRL-Open-1.0.txt) covers adapters, ongoing training and discarded experiments.

## Choose a variant

Pick **one** license. All four allow personal use, commercial software, proprietary apps, coding tools, inference, retrieval and fixed-model embeddings. The training condition changes.

| License | What a trainer must do |
| --- | --- |
| [![Open](badges/AIRL-Open-1.0.svg)](licenses/AIRL-Open-1.0.txt) | Publish a usable model and credit, even for commercial training. |
| [![NoTrain](badges/AIRL-NoTrain-1.0.svg)](licenses/AIRL-NoTrain-1.0.txt) | Obtain permission before any training. |
| [![Commercial](badges/AIRL-Commercial-1.0.svg)](licenses/AIRL-Commercial-1.0.txt) | Obtain permission for commercial training. Noncommercial training may stay private. |
| [![Attribution](badges/AIRL-Attribution-1.0.svg)](licenses/AIRL-Attribution-1.0.txt) | Publish credit. The model may stay private. |

A rights holder can negotiate [separate paid terms](examples/permission-request.md). AIRL sets no fee. [Compare real-world cases](docs/scenarios.md) · [Design references](docs/limits.md#design-references)

## Try it locally

Git and Python 3.10+ are enough. The CLI runs offline after cloning. No account, API key or packages required.

```sh
git clone --depth 1 https://github.com/LeonardSEO/AIRL.git && cd AIRL && python3 airl.py demo
```

[![CLI comparison of Open and Attribution using the same four scenarios](assets/demo.gif)](docs/cli.md)

The demo displays policy summaries. It does not inspect a model or determine your legal rights.

## Put it in a repository

**By hand** — Copy the [Open template](licenses/AIRL-Open-1.0.txt) to `LICENSE`, fill in the year and rights holder, then copy its [matching policy](policies/AIRL-Open-1.0.json) to `airl.json`. Keep third-party notices. For another variant, use the matching pair from [licenses](licenses/) and [policies](policies/).

**With the CLI** — Preview a change to an existing directory. The command below writes nothing.

```sh
python3 airl.py apply ../my-project --variant open --year 2026 --holder "Your Name"
```

[Installation, explicit write flags and MIT migration](docs/cli.md) · [Badge and package metadata](docs/metadata.md)

## Help test the wording

**If a lab publishes an adapter but the base model is paywalled, has it given anything back?** Under this draft the answer is no. Anyone should be able to reconstruct and use the trained model.

[Bring a harder case](https://github.com/LeonardSEO/AIRL/issues/new?template=scenario.yml). Include the clause, what changed during training and what the public can actually download. [Contributing guide](CONTRIBUTING.md)

---

This repository uses [AIRL-Open 1.0, public draft 1](LICENSE). Anyone may copy and apply the license instruments under the reuse permission at the end of each text. The English terms control. Summaries, badges and JSON are informational.
