# Metric Drift Gate

Check whether metrics from a local experiment rerun stay within an absolute tolerance. Use Python 3.10 or later. No dependencies are needed.

    python -B compare_runs.py before.json after.json --tolerance 0.02

The sample reports an accuracy delta of 0.01 and passes. Supply two JSON objects with finite numeric metric values. A baseline metric missing from the rerun or moving beyond the tolerance in either direction causes exit status 1. Extra rerun metrics are ignored. Invalid input exits 2.

Run tests with python -B -m unittest -v.
