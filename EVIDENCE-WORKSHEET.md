# Android audit evidence worksheet

| Record | Evidence |
| --- | --- |
| Artifact identity | APK hash, package name, version, and source |
| Test environment | Emulator OS, build number, device configuration and tool versions |
| Static review | Manifest declaration or source excerpt, location, and expected behavior |
| Runtime observation | Timestamp, user action and observed application or network behavior |
| Finding disposition | Confirmed, configuration-only, inconclusive, or remediated |

## Worked example with synthetic data

The manifest of a fictional training app declares an analytics service. A static export establishes that the component exists. A runtime observation from a normal app launch records no service activity. The evidence supports **configuration-only** status for this observation. Record the scenario and keep the raw capture private if it contains tokens or personal data.

For remediation checks, compare builds under the same emulator configuration. Record the fix revision and re-check both expected behavior and the original control.
