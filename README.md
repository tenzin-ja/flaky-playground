# flaky-playground

A sandbox repository with **deliberately flaky tests**, used to develop and demo
[Flaky Test Tracker](https://github.com/tenzin-ja/flaky-tracker).

- `tests/test_cart.py`: stable tests that should always pass
- `tests/test_flaky.py`: tests that fail at random (rate set by `FLAKE_RATE`,
  default 30%)

CI runs on every push and pull request, with two jobs:

- `lint` runs Ruff and uploads nothing.
- `test` runs pytest with `--junitxml` and uploads the report as an artifact
  named `test-results-unit-<attempt>`, the format the tracker reads. `unit` is
  the suite and `<attempt>` is the run attempt: 1 for the first run, 2 after a
  re-run. Keep the upload step's name: it marks which job runs the tests.

To generate flakiness on demand, re-run the workflow from the **Actions** tab
("Re-run all jobs") or trigger it manually with **Run workflow**.
