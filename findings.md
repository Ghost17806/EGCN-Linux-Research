# What the fan readings show

## EGCN34WW · Ghost17806 · December 2026

The test machine was an IdeaPad Gaming 3 15IMH05 (81Y4) running CachyOS with an i5-10300H and GTX 1650. The embedded controller identified itself as 0x8227, version 0x2A4.

On December 3, Ghost17806 supplied the DSDT, 13 SSDTs, kernel messages and read-only fan diagnostics. The December 4 follow-up included embedded controller snapshots, sensor readings and a boost test. The firmware status query WMAA(0x14) stayed at zero even as both tachometers rose. A zero reply therefore cannot distinguish the two states in this test.

After boost was disabled, the first sensor sample was 5,300 / 5,200 RPM. The timed monitoring series began later at 4,300 / 4,200 RPM. Both fans reached 2,700 RPM by 110 seconds into monitoring. CPU temperature ranged from 46 to 61 °C during monitoring.

## EGCN41WW · Ancarchyland · December 2026

Another contributor observed a similar mismatch between status and measured speed. During ramp-down the first fan fell from 6,900 to 2,800 RPM over the reported samples. The second ended at 2,800 RPM, still 200 RPM above its baseline.

## Interpretation

The upstream collaborator st0nie credited both testers on December 7. [Commit 54d57d6](https://github.com/johnfanv2/LenovoLegionLinux/commit/54d57d6) enabled fan unlock without firmware status readback and added reading of the eight-point EC2 fan table. Reading a table does not demonstrate that custom curves can be written. The measurements alone also cannot distinguish a raised fan ceiling from a direct request for high speed.

For a stronger comparison, repeat runs on one machine with the same workload, ambient temperature, starting temperatures and power profile. Record the exact time of each transition and compare the same elapsed intervals.

## Data provenance

[Issue #257](https://github.com/johnfanv2/LenovoLegionLinux/issues/257) contains the original reports, attachments and developer replies. The CSV transcribes selected numerical observations. Blank seconds indicate an unspecified time or baseline. Boost seconds count from enabling. Monitor seconds use each reporter's own ramp-down clock. Do not join those clocks into one continuous timeline. No samples were interpolated.

The archive summarizes public evidence and local research notes. Raw diagnostic archives and unpublished driver experiments are excluded.
