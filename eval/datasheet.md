# Datasheet: CORD v2 as used by ReceiptLens (split manifest 1.0.0)

It follows the course [datasheet template](https://github.com/melhadad/llm-se-2027/blob/main/evaluation/datasheet.md). The M2 spec (§3.4, item 14) asks for four more things, which are added where they fit: the named distribution, known leakage, version and hash, and the slices. Terms follow [docs/glossary.md](../docs/glossary.md). The fetch commands, the sealing rules and the label-error policy are in [data/README.md](../data/README.md).

**Named distribution:** the public sample of 1,000 Indonesian shop and restaurant receipt photos in CORD v2. A result on it describes these receipts. It does not describe receipts from other countries, languages or currencies.

## 1. Motivation

* **Purpose:** The authors published CORD for research that combines OCR with semantic parsing of receipts ([clovaai/cord](https://github.com/clovaai/cord)). ReceiptLens uses it to develop and evaluate Extraction and the arithmetic rules. The course brief names it for project P1.
* **Creators & Funding:** CLOVA AI (NAVER). The authors' page does not name a funder.
* **Other comments:** This datasheet covers only CORD v2. Receipts with dates and Merchant names must come from another source, and they need their own datasheet.

## 2. Composition

* **Instances:** One instance is one receipt photo with its labels. The labels are JSON. In `dev_validation` the only groups are `menu` (Line Items), `sub_total` and `total`. Some payment fields, such as cash and change, are still in `total`, and we do not use them.
* **Count & Splits:** 1,000 receipts, listed by index in [cord_v2_splits.json](../data/manifests/cord_v2_splits.json).

| Split | CORD split | Receipts | Sealed | Use |
| --- | --- | ---: | --- | --- |
| `dev_validation` | `validation` | 100 | No | Dev: every development result is reported on it |
| `dev_train` | `train` | 500 | No | A fixed slice of 100 receipts trains the optimizer. The other 400 stay in reserve |
| `ci_slice` | `validation` | 30 | No | Part of `dev_validation`, for the CI regression gate |
| `test_official` | `test` | 100 | Yes | Scored once |
| `test_extended` | `train` | 300 | Yes | Shares no index with `dev_train`. The precision gate does not use it, and it stays sealed in Milestone 2 ([ADR 7](../docs/adr/0007-dataset-split-and-thresholds.md)) |

The group decided the use of `dev_validation` and `dev_train` on 2026-12-24. The reserve may be added only by a recorded amendment, if a result is inconclusive. The 100 receipts of the optimizer's slice were drawn with seed 202701 and are listed in [optimizer_slice.json](optimizer_slice.json).

* **Sampling:**
  * CORD v2 is a sample. The authors describe over 11,000 receipts and published 1,000. Their page does not say how the 1,000 were chosen, so we cannot claim that they are representative.
  * We kept CORD's `validation` and `test` splits whole, and divided its `train` split into 500 and 300 receipts with seed 202701. No receipt was removed.
* **Sensitive Data & Gaps:**
  * **Missing labels:**
    * No receipt has a date or store label. The authors removed `store_info`, `payment_info` and `etc` before publication, "due to Indonesian legal issues". Dates and Merchant names therefore cannot be scored on CORD.
    * In `dev_validation`, 2 of 100 receipts have no labelled total (`dev_validation/29` and `/49`) and 33 have no `sub_total` group. The receipts without a total stay in the data. Total Exact Match leaves them out, and every report states their number.
    * In `dev_train`, 19 of 500 receipts have no labelled total and 167 have no labelled subtotal.
    * CORD has no Expense Category and no human review decision. The team labels these itself.
  * **Label errors and noise:**
    * `dev_train/58` and `dev_train/109` are the same photo, byte for byte, with different labels. In one, the item number is a separate field. In the other, it is part of the item name. The amounts are the same. This is the only exact duplicate among the 600 open receipts.
    * With the labels as a perfect Extraction, 90 of the 100 `dev_validation` receipts pass the arithmetic rules, and 408 of the 500 `dev_train` receipts (81.6%). Of the 8 failures in `dev_validation`, 2 come from gaps in CORD's labels ([domain-model.md §10](../docs/domain-model.md#10-evidence-from-cord-v2-dev-labels)). The failures in `dev_train` were not looked at one by one.
    * Some amount labels are not plain amounts, such as `-`, `0)`, `10% 4,818` or `57,0000`. The Core treats them as Unreadable. In `dev_train`, 35 receipts are not checkable: 18 because of such labels and 17 because they have no labelled total. The other 2 receipts without a total fail the Line Rule.
  * **Sensitive data:** The published labels leave out store and payment information, as described above. The photos as a whole were not checked for personal data. Text that a photo shows can also appear in the raw outputs under `eval/runs/`.
    * **Check of the saved OCR text** (2026-12-25, coding agent): the text of the 100 `dev_validation` receipts was searched for long numbers, emails, and words such as `Telp`, `NPWP` or `Kasir`. The texts of receipts 41 and 77 were read in full, and the photos of 28, 29, 33 and 41 were opened. No name, address, email or card number was found. A name without such a word next to it could be missed.
    * **What was found:** the Merchant's phone number in `dev_validation/41`, partly misread by OCR, and a gift voucher number in `dev_validation/33`. Both can be seen in the public CORD photos.

## 3. Collection Process

* **Acquisition:** Photos of receipts "collected from shops and restaurants" in Indonesia. The authors' page does not say who took the photos or with which devices.
* **Timeframe:** Unknown. The authors' page gives only release dates: v0 in December 2019, and v1 and v2 on Hugging Face in July 2022. The receipts are therefore from 2019 or earlier.
* **Consent & Ethics:** Not stated on the authors' page, apart from the legal reason for the removed labels.

## 4. Preprocessing, Cleaning, and Labeling

* **Preprocessing & Cleaning:** We use the photos and labels as Hugging Face serves them. [fetch_cord.py](../data/fetch_cord.py) saves each photo and records its SHA-256. Amounts are normalised by the Core when a result is scored, not in the stored data.
* **Labeling:** The labels are the authors'. For v2 they checked all the data and corrected wrong labels. Their page does not state who labelled the receipts or how well the labellers agreed. The team has not changed any label.
* **Raw Data Availability:** The photos and labels are fetched into `data/raw/`, which is not in Git.

## 5. Uses

* **Recommended Uses:** Extraction of Line Items, subtotal, tax, service charge, discount and total from Indonesian receipts, and checks of the arithmetic rules.
* **Limitations & Misuses:** Not suitable for dates, Merchant names, currencies other than IDR, Duplicates, or claims about receipts in general.
* **Known leakage:**

| Leak | Effect |
| --- | --- |
| The arithmetic rules were refined on the `dev_validation` labels. | The 90% on `dev_validation` can be too optimistic for other receipts. On `dev_train` it is 81.6%. |
| CORD is public, and hosted VLMs may have seen it, including its `test` split. | A VLM result can be too high. The Baseline does not have this advantage. |
| `dev_train` and `test_extended` both come from CORD `train`. | They share no index, but receipts of the same Merchant, or a second copy of a photo, can be in both. The duplicate above shows that copies exist. This cannot be checked while `test_extended` is sealed. |
| A model trained on CORD `train` has seen `dev_train` and `test_extended`. | Such a model cannot be scored fairly on them. |
| 60 `dev_train` photos were used to build the Baseline: 40 for tuning and 20 as a check. `dev_train/0` was opened, and `dev_train/58` is the same photo as `dev_train/109` in the check. | Baseline results on `dev_train` must leave these 62 out, which leaves 438. They are listed in [development_images.json](baseline/development_images.json). |
| `dev_validation/0` was opened before Baseline version 1 ran. | The result of version 1 is also reported without it. |
| Version 1's 50 failures on `dev_validation` were inspected before Baseline version 2 was written. | The result of version 2 on `dev_validation` is not an independent evaluation. All 100 receipts count as seen, so its result without seen receipts is empty. |
| The exceptions `ROUND` and `ROYAL` in the currency check come from `dev_train`. The 0 decimal places for IDR were chosen after counting fractional amounts in all 600 open receipts, and the Plausible Range for IDR after measuring their labelled totals. | All these choices were made on open data only. |

* **Slices we report, and why:**

| Slice | Why |
| --- | --- |
| Receipts not seen during development | Shows whether the photos we looked at raise the Baseline's result. |
| Tax Treatment | Shows whether a looser treatment lets wrong Extractions pass. |
| No repair, and each Repair Source | Shows what the Repair Loop adds to Total Exact Match, which is the question of project P1. |
| No repair, and each Repair Classification | Shows whether the repairs that may be Auto-posted are as reliable as Receipts without a repair. |
| Review Reason | Shows why Receipts Need Review. |
| Expense Category | Shows a rare category that the overall number hides. |

The harness reports the first slice for every extractor that lists its seen receipts. [metrics.py](metrics.py) calculates the others. The Expense Category slice stays empty until the team's labels exist. These slices need the Decision Records. It can build them for an extractor that reads no Line Items, such as the [Baseline](baseline/README.md#result-of-version-2-on-dev_validation). For an extractor that reads Line Items it also needs the Expense Category and the repair of every Receipt, so those slices wait for the categorizer and the Repair Loop. Every slice except the first is required by the [verification plan, §6.2](../docs/verifiability.md).

## 6. Distribution

* **Access & Licensing:** Public on [Hugging Face](https://huggingface.co/datasets/naver-clova-ix/cord-v2) under CC BY 4.0, which requires attribution. ReceiptLens does not redistribute the photos.
* **Fees & Restrictions:** No fee and no access request. The sealed splits are restricted by our own rule: the fetch script refuses them without an explicit option.

## 7. Maintenance

* **Maintainer:** The dataset is maintained by its authors on [GitHub](https://github.com/clovaai/cord). In ReceiptLens, Aviel Pertsovsky owns the split manifest and Shay Hahiashvili owns this datasheet.
* **Updates & Versioning:** The Hugging Face version was last changed in July 2022. A change to our splits needs a new manifest version. A confirmed label error in the open splits is recorded in a separate errata file, and the original labels are not changed ([data/README.md §4](../data/README.md#4-label-error-policy)).

| Version | Value |
| --- | --- |
| Dataset | `naver-clova-ix/cord-v2`, revision `7f0115a4b758a71d6473b8d085751692da2fef98` (the current one on 2026-12-25; the fetch script does not pin it) |
| Split manifest | 1.0.0, created 2026-12-07, seed 202701 |
| `splits_sha256` | `1ab7996de6565ef1bf213a3bce55e03c2e4510640321c7646d7309a82e5bef7f` |
| `dev_validation.jsonl` | `4e97d6b85848470474b7ae3930edcfb30752b1f3cc3caf533a13947b014aceb3` |
| `dev_train.jsonl` | `0d9a9d52ca4ec2ba1e8deed71cdce638b7735e92ab73496f1a0f298461c7616b` |

The last two are SHA-256 values of the files fetched locally on 2026-12-25. The manifest does not pin them yet. `splits_sha256` covers only the lists of indices. The sealed splits have not been fetched, so they have no data hash.
