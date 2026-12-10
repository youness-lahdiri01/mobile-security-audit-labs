# Mobile audit evidence inventory

Use the inventory after collecting observations with MobSF, an emulator, or an authorized traffic capture. Assign each observation a stable ID. Keep the APK hash and environment details in the [evidence worksheet](EVIDENCE-WORKSHEET.md).

## Run the example

From the repository root, run with Python 3. No external packages are required.

```sh
python evidence_inventory.py example-inventory.csv
```

The synthetic example returns three observations and flags two for review. The JSON summary includes counts by method and review status.

| Column | Accepted value |
| --- | --- |
| id | Unique ID such as `MOB-001` |
| method | `static`, `runtime`, or `network` |
| evidence | A reference to a retained artifact, required once an observation leaves pending status |
| status | `pending`, `confirmed`, `inconclusive`, or `remediated` |
| summary | Short description of the observation |

A confirmed observation records what the evidence shows. Assess security impact separately. Keep credentials and raw captures in your approved evidence storage and use opaque references in the inventory.
