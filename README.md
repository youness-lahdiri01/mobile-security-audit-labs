# Mobile Security Audit Labs


Portfolio of Android security labs covering static analysis, dynamic analysis, and controlled traffic review.


| Area | Published lab |
| --- | --- |
| Static APK analysis | [MobSF static analysis](https://github.com/youness-lahdiri01/LAB-6-Analyse-statique-d-un-APK-avec-MobSF) |
| Runtime behavior | [MobSF dynamic analysis](https://github.com/youness-lahdiri01/LAB-7-Analyse-Dynamique-Mobile-avec-MobSF) |
| Traffic review | [Android traffic analysis with Burp Suite](https://github.com/youness-lahdiri01/LAB-Analyse-du-trafic-Android-avec-Burp-Suite) |


The labs document complementary views of application security. Static findings can be compared with observed runtime behavior and network traffic.


Related tool: [Android Attack Surface Mapper](https://github.com/youness-lahdiri01/Android-Attack-Surface-Mapper).

## Run the evidence inventory

```sh
python evidence_inventory.py example-inventory.csv
```

The example summarizes three synthetic observations and identifies two that need review. See the [inventory guide](EVIDENCE-INVENTORY.md) for the CSV format and the [evidence worksheet](EVIDENCE-WORKSHEET.md) for collection notes.
