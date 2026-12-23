# EGCN Linux Research

Fan telemetry on the **Lenovo IdeaPad Gaming 3 15IMH05 (81Y4)** running Linux.

Both fans gained **2,700 RPM in ten seconds** on EGCN34WW. The firmware status query returned zero before and after. That makes actual fan speed the useful measurement when checking whether boost engaged on this machine.

| BIOS | Reporter | Baseline RPM (1 / 2) | Boost RPM (1 / 2) | Change (1 / 2) |
|---|---|---:|---:|---:|
| EGCN34WW | Ghost17806 | 3,400 / 3,200 | 6,100 / 5,900 | +2,700 / +2,700 |
| EGCN41WW | Ancarchyland | 2,800 / 2,600 | 6,900 / 6,400 | +4,100 / +3,800 |

These are separate community tests with different starting conditions. They cannot establish that a BIOS update increases cooling performance.

[Research notes](findings.md) · [Selected measurements](observations.csv) · [Upstream discussion #257](https://github.com/johnfanv2/LenovoLegionLinux/issues/257)

## Record fan speeds

Use Python 3.9+ on Linux with a driver that exposes fan inputs through hwmon. No third-party packages or elevated privileges are needed when the files are readable.

```sh
python3 fans.py --samples 30 --interval 2 > readings.csv
```

The recorder reads visible fan sensors once per sample. Each row contains elapsed seconds, the hwmon device, the driver name, the sensor name and RPM. Match sensors by device and channel within a run. Device numbers can change after reboot. A missing reading is never reported as zero. Check stderr and the exit code before using a partial log.

The recorder never changes fan settings or loads a driver. It does not collect usernames, serial numbers or raw firmware. The historical CSV uses a separate format because the original reports summarize pairs of fans.

## Check the project

```sh
python3 -m unittest discover -s . -v
```

Tests use simulated Linux sensor files and the published data. The new recorder has not yet been validated on a physical 81Y4.

## Contribute a measurement

Include the model, BIOS, kernel, driver revision, power profile, workload and sampling interval. State when monitoring started relative to any change. Review logs before sharing. Leave out serial numbers, account names and raw memory dumps.

This independent research archive credits the upstream [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux) developers for driver implementation. Report driver bugs there with a reproducible case.
