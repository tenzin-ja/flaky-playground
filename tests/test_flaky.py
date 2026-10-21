"""Deliberately flaky tests.

They fail at random so the tracker has real flakiness to detect. The failure
rate is controlled by the FLAKE_RATE environment variable (default 0.3).
"""

import os
import random
import time

FLAKE_RATE = float(os.environ.get("FLAKE_RATE", "0.3"))


def test_random_network_blip():
    """Simulates a dependency that occasionally times out."""
    if random.random() < FLAKE_RATE:
        raise TimeoutError("upstream price service timed out after 2.0s")


def test_timing_sensitive_cache():
    """Simulates a test that depends on timing."""
    start = time.monotonic()
    time.sleep(random.uniform(0, 0.02))
    elapsed_ms = (time.monotonic() - start) * 1000
    threshold_ms = 20 * (1 - FLAKE_RATE)
    assert elapsed_ms < threshold_ms, f"cache warmup took {elapsed_ms:.1f}ms"


def test_unordered_results():
    """Simulates a test that wrongly assumes result order."""
    results = ["base1-4", "base1-2", "base1-15"]
    if random.random() < FLAKE_RATE:
        random.shuffle(results)
    assert results[0] == "base1-4"
