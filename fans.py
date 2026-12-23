"""Record readable Linux hwmon fan channels as CSV on stdout."""
import argparse
import csv
import math
from pathlib import Path
import re
import sys
import time


def read_fans(root):
    for path in sorted(root.glob("hwmon*/fan*_input")):
        if not re.fullmatch(r"fan[0-9]+_input", path.name):
            continue
        try:
            rpm = int(path.read_text().strip())
            if rpm < 0:
                raise ValueError("negative RPM")
        except (OSError, ValueError) as error:
            print(f"Skipping {path}: {error}", file=sys.stderr)
            continue
        try:
            driver = (path.parent / "name").read_text().strip()
        except OSError:
            driver = "unknown"
        yield path.parent.name, driver, path.name.split("_")[0], rpm


def record(root, samples, interval, output):
    writer = csv.writer(output)
    start = time.monotonic()
    for index in range(samples):
        elapsed = time.monotonic() - start
        rows = list(read_fans(root))
        if not rows:
            print("No readable fan inputs. Check hwmon driver support.", file=sys.stderr)
            return 1
        if index == 0:
            writer.writerow(["elapsed_s", "device", "driver", "channel", "rpm"])
        for row in rows:
            writer.writerow([f"{elapsed:.3f}", *row])
        output.flush()
        if index + 1 < samples:
            time.sleep(interval)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=1, help="number of readings per channel")
    parser.add_argument("--interval", type=float, default=1, help="seconds between readings")
    args = parser.parse_args()
    if args.samples < 1 or not math.isfinite(args.interval) or args.interval <= 0:
        parser.error("samples and interval must be positive and finite")
    raise SystemExit(record(Path("/sys/class/hwmon"), args.samples, args.interval, sys.stdout))
