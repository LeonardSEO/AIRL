# Where the line falls

These examples assume you rely on the current draft and no independent permission or legal exception applies. Each row concerns a different act. Keep notices with distributed copies or substantial portions.

| Situation | Open | NoTrain | Commercial | Attribution |
| --- | --- | --- | --- | --- |
| Build a paid app using Claude Code, Codex or Cursor | Yes | Yes | Yes | Yes |
| Search private docs using an unchanged embedding model | Yes | Yes | Yes | Yes |
| Benchmark without parameter changes | Yes | Yes | Yes | Yes |
| Train a public model for a paid service | Release + credit | Ask | Ask | Credit |
| Fine-tune privately for internal business use | Ask | Ask | Ask | Credit |
| Keep a noncommercial research model private | Ask | Ask | Yes | Credit |
| Publish a noncommercial adapter with a fully qualifying base | Release + credit | Ask | Yes | Credit |
| Sell the software without training | Yes | Yes | Yes | Yes |

**Ask** means obtain separate permission first. **Release** means meeting all of Open §3, including the code, data information and reuse terms. **Credit** means a public record meeting the variant's timing and retention requirements.

## AIRL-Open Draft 2 and long runs

Day 0 is the first parameter update using the Work. Each release includes the actual runnable state, code, data information and credit. The examples below assume no earlier use or supply.

| Run | Checkpoints | Final deadline |
| --- | --- | --- |
| Ends on day 80 | None | Day 90, the next boundary |
| Ends on day 200 | Days 90 and 180 | Day 230 |
| Paused on day 100, resumed on day 170 | Days 90 and 180 if still running | The schedule never resets |

If the day 200 result is deployed on day 205, publish before deployment. Keep each release available for at least three years and throughout any longer supply or deployment. Attribution retains its own draft 1 schedule.

## Four boundary cases

**The tool provider keeps chats.** Reading code to answer your question is ordinary inference. If the provider later trains on the captured code, evaluate that use separately. Check its terms and data controls before sending material. AIRL cannot change the provider's settings.

**A model learns through synthetic examples.** If the trainer copies the Work to generate a specialized training set, §2 covers that preparation to the extent permission is legally required. An independently written example using an unprotected idea is different. AIRL does not grant ownership of facts, general know-how or all outputs.

**An experiment fails.** A team starts on day 0 and deletes its abandoned checkpoints on day 20. If it never deployed or supplied the model and carries no learned result forward, Open and Attribution waive publication under §3. Keeping a useful private checkpoint past day 90 fails that exception. NoTrain has no experiment exception.

**Deployment starts early.** A team trains on day 0 and plans to use the result internally on day 12. Under Open it must publish before that deployment. If the service remains available for five years, the release must also remain accessible throughout those years. If the service closes after a month, the three-year minimum still applies.

## An example model release

A model page might contain a download, checksums, the base revision, a tokenizer, an inference example, training scripts, preprocessing steps, run settings, data sources and selection criteria, rights for each component and a searchable [credit record](../examples/model-credit.json). The example JSON only illustrates credit. It cannot substitute for the release.
