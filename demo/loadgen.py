"""Load generator: sends traffic to the demo app in a repeating daily pattern."""

import math
import os
import random
import time
import urllib.request

BASE = 20  # average requests per second
SWING = 15  # how far traffic rises and falls around the average
DAY = 3600  # one pretend day, in seconds
NOISE = 0.1  # random variation, as a share of the current traffic (10%)
BURST = 1.5  # traffic is multiplied by this during a burst
BURST_CHANCE = 0.002  # chance that a burst starts, checked every second
BURST_SECONDS = 30


def target_rate(t: float) -> float:
    """Return how many requests per second to send, t seconds after the start."""

    traffic = BASE + SWING * math.sin(2 * math.pi * t / DAY)
    return traffic


def add_noise(rate: float, rng: random.Random) -> float:
    """Return the rate with some random variation, like real traffic."""

    return rng.gauss(rate, rate * NOISE)


URL = os.environ.get("TARGET_URL", "http://127.0.0.1:8000/work")


def send_request() -> None:
    """Open the demo app's work page once."""
    try:
        urllib.request.urlopen(URL, timeout=5).read()
    except OSError as err:
        print(f"request failed: {err}", flush=True)


def main() -> None:
    rng = random.Random(42)  # fixed seed: same traffic pattern every run
    start = time.monotonic()
    burst_until = start
    while True:
        now = time.monotonic()
        rate = add_noise(target_rate(now - start), rng)
        if now < burst_until:
            rate = rate * BURST
        elif rng.random() < BURST_CHANCE:
            burst_until = now + BURST_SECONDS

        for _ in range(round(rate)):
            send_request()
        print(f"{rate:.0f} requests", flush=True)
        time.sleep(max(0, 1 - (time.monotonic() - now)))  # wait out the second


if __name__ == "__main__":
    main()
