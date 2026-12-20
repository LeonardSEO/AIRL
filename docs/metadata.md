# Metadata and badges

The license text controls. Copy exactly one pair. Change the notice in the text, preserve all other required notices and name the files `LICENSE` and `airl.json` in your project.

| Template | Policy | Custom reference |
| --- | --- | --- |
| [Open](../licenses/AIRL-Open-1.0-draft.2.txt) | [JSON](../policies/AIRL-Open-1.0-draft.2.json) | `LicenseRef-AIRL-Open-1.0-draft.2` |
| [NoTrain](../licenses/AIRL-NoTrain-1.0.txt) | [JSON](../policies/AIRL-NoTrain-1.0.json) | `LicenseRef-AIRL-NoTrain-1.0` |
| [Commercial](../licenses/AIRL-Commercial-1.0.txt) | [JSON](../policies/AIRL-Commercial-1.0.json) | `LicenseRef-AIRL-Commercial-1.0` |
| [Attribution](../licenses/AIRL-Attribution-1.0.txt) | [JSON](../policies/AIRL-Attribution-1.0.json) | `LicenseRef-AIRL-Attribution-1.0` |

These are local [SPDX license references](https://spdx.github.io/spdx-spec/v2.3/other-licensing-information-detected/), not registered SPDX License List IDs. Provide the full extracted text with the reference in an SPDX document. Check your registry's support before publishing. Cite the draft and pin the AIRL commit when incorporating terms. GitHub may show a custom license as “Other”.

## Reading the policy

The `airl-policy/1` format is specific to this project. Check the identifier, draft and full license text together. Unknown fields or a missing file cannot establish permission. A null publication field means this variant offers no public-release path or duty. Read the training field separately. The reservation describes only training outside the grant. It is not a universal opt-out protocol.

| Training value | Interpretation |
| --- | --- |
| `public-model-and-credit` | Section 3 requires a qualifying release and attribution. |
| `no-training` | No training permission in the license. |
| `noncommercial-training-only` | Commercial training requires a separate agreement. |
| `public-credit` | Credit is required. Weights may remain private. |

## Package examples

For [npm](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/#license), put the following field in `package.json` and check that the packed archive includes the file.

```json
{ "license": "SEE LICENSE IN LICENSE" }
```

For [Cargo](https://doc.rust-lang.org/cargo/reference/manifest.html#the-license-and-license-file-fields) use `license-file = "LICENSE"` in the package section. For Python projects using [PEP 639 metadata](https://peps.python.org/pep-0639/), check backend support for the custom reference and include the actual license file in your distribution. Update only your own package entries.

## README badges

The links assume a root README and license. For a stable local badge, copy the corresponding SVG into your project and change the image path.

```md
[![AIRL Open Draft 2](https://raw.githubusercontent.com/LeonardSEO/AIRL/main/badges/AIRL-Open-1.0-draft.2.svg)](LICENSE)
[![AIRL NoTrain 1.0](https://raw.githubusercontent.com/LeonardSEO/AIRL/main/badges/AIRL-NoTrain-1.0.svg)](LICENSE)
[![AIRL Commercial 1.0](https://raw.githubusercontent.com/LeonardSEO/AIRL/main/badges/AIRL-Commercial-1.0.svg)](LICENSE)
[![AIRL Attribution 1.0](https://raw.githubusercontent.com/LeonardSEO/AIRL/main/badges/AIRL-Attribution-1.0.svg)](LICENSE)
```
