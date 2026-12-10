# Mobile Security Audit Labs

[![Validate evidence inventory](https://github.com/youness-lahdiri01/mobile-security-audit-labs/actions/workflows/inventory.yml/badge.svg)](https://github.com/youness-lahdiri01/mobile-security-audit-labs/actions/workflows/inventory.yml)

Android security labs covering APK inspection, runtime observation, and traffic review. This repository connects the lab write-ups to a Python tool that validates an evidence inventory and reports which observations still need analyst review.

## Quick start

From the repository root, run the synthetic example with Python 3. The tool uses the standard library and runs without an APK, emulator, or proxy.

```bash
python evidence_inventory.py example-inventory.csv
```

The example returns three observations. The two IDs under `needs_review` correspond to an inconclusive runtime observation and a pending network review.

```json
{
  "total": 3,
  "by_method": {"network": 1, "runtime": 1, "static": 1},
  "by_status": {"confirmed": 1, "inconclusive": 1, "pending": 1},
  "needs_review": ["MOB-002", "MOB-003"]
}
```

## Labs and evidence

| Method | Lab | Evidence to record |
| --- | --- | --- |
| Static | [APK inspection with MobSF](https://github.com/youness-lahdiri01/LAB-6-Analyse-statique-d-un-APK-avec-MobSF) | APK hash and relevant manifest excerpt or report reference |
| Runtime | [Dynamic analysis with MobSF](https://github.com/youness-lahdiri01/LAB-7-Analyse-Dynamique-Mobile-avec-MobSF) | Emulator version, scenario, timestamp, and observed behavior |
| Network | [Android traffic review with Burp Suite](https://github.com/youness-lahdiri01/LAB-Analyse-du-trafic-Android-avec-Burp-Suite) | Sanitized record of the observed traffic under the authorized scenario |

1. Record the test scope, APK version, and environment in the [evidence worksheet](EVIDENCE-WORKSHEET.md).
2. Give each observation a stable ID and record it using the [inventory CSV format](EVIDENCE-INVENTORY.md). Reference raw evidence by ID and store the original separately.
3. Run the inventory tool and review the IDs it returns. Use the evidence itself to assess impact and document any retest against the relevant app build.

The tool validates fields and produces review counts. The analyst checks whether the referenced evidence supports the observation and assesses security impact.

## More Android security labs

| Lab | What it documents |
| --- | --- |
| [APK static analysis with JADX, dex2jar, and JD-GUI](https://github.com/youness-lahdiri01/LAB-4-Analyse-statique-d-un-APK-avec-JADX-GUI-dex2jar-JD-GUI) | Review of application code and APK structure using Java decompilation tools. |
| [Android surface review with Drozer](https://github.com/youness-lahdiri01/Analyse-de-surface-d-attaque-Android-avec-Drozer-audit-d-fensif-en-environnement-autoris-) | Defensive review of Android components exposed by an application in an authorized lab. |
| [Mobile posture review with BeVigil and Yaazhini](https://github.com/youness-lahdiri01/Analyse-de-posture-et-exposition-d-applications-mobiles-avec-BeVigil-et-Yaazhini) | Review of mobile application exposure and security posture using two analysis tools. |
| [Mobexler lab setup](https://github.com/youness-lahdiri01/Mise-en-place-du-lab-Mobexler-snapshot-clean-) | Setup of a mobile testing environment with a clean snapshot for repeatable lab sessions. |
| [Frida installation guide](https://github.com/youness-lahdiri01/Guide-d-installation-de-Frida) | Setup of the instrumentation tooling used to observe applications in an Android lab. |

## Repository files

| File | Purpose |
| --- | --- |
| [evidence_inventory.py](evidence_inventory.py) | Validates the CSV and emits a JSON summary |
| [example-inventory.csv](example-inventory.csv) | Synthetic example spanning the three audit methods |
| [EVIDENCE-WORKSHEET.md](EVIDENCE-WORKSHEET.md) | Template for documenting scope, environment, and observations |
| [EVIDENCE-INVENTORY.md](EVIDENCE-INVENTORY.md) | CSV field definitions and usage |
| [test_evidence_inventory.py](test_evidence_inventory.py) | Tests for the example and invalid inputs |

## Run the tests

```bash
python -m unittest discover -v
```

GitHub Actions runs the suite and the documented example on pushes and pull requests. For complementary manifest-level analysis, see [Android Attack Surface Mapper](https://github.com/youness-lahdiri01/Android-Attack-Surface-Mapper).
