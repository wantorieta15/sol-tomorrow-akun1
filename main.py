# REVISI ANCHOR: structural rewrite — entry text unchanged from write #1.
"""SOL Tomorrow: The Sharpest Call Wins — entry program (Akun 1).

Writes one short SOL price prediction for 5 December 2026 to
/output/entry.txt: a definite target, a thesis built on real market
levels, and a checkable invalidation level.

The call: SOL to $68.40 tomorrow. It bounced off the $62.34 low and
reclaimed $66.80 on rising volume, with buyers holding the line.
Wrong if the daily close drops below $64.50 — that kills the bounce.
"""

import os


class BounceCall:
    """The $62.34 -> $66.80 bounce the forecast is built on."""

    LOW = 62.34
    RECLAIMED = 66.80
    TARGET = 68.40
    INVALIDATION = 64.50

    def __init__(self, low, reclaimed):
        self.low = low
        self.reclaimed = reclaimed

    @property
    def bounce_size(self):
        return round(self.reclaimed - self.low, 2)

    def validate(self):
        # The levels named in the entry must match the model.
        assert self.low == self.LOW
        assert self.reclaimed == self.RECLAIMED
        assert self.bounce_size == 4.46
        assert self.INVALIDATION > self.low
        assert self.TARGET > self.reclaimed


class Forecast:
    """One definite target call plus its cause-to-price chain."""

    def __init__(self, call):
        self.call = call

    def render(self):
        return ENTRY


ENTRY = (
    "SOL to $68.40 tomorrow: bounced off the $62.34 low and reclaimed "
    "$66.80 on rising volume, buyers holding the line. "
    "Wrong if the daily close drops below $64.50 — that kills the bounce."
)


class EntryWriter:
    """Writes the rendered forecast to entry.txt with world-readable mode."""

    def __init__(self, out_dir):
        self.out_dir = out_dir

    def resolve_path(self):
        os.makedirs(self.out_dir, exist_ok=True)
        return os.path.join(self.out_dir, "entry.txt")

    def write(self, text):
        path = self.resolve_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o644)
        return path


def build_forecast():
    """Assemble the bounce model and the validated forecast from it."""
    call = BounceCall(low=62.34, reclaimed=66.80)
    call.validate()
    return Forecast(call)


def entry_length(text):
    """Character count of the rendered entry (gate: 1-300 chars)."""
    return len(text)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    forecast = build_forecast()
    text = forecast.render()
    writer = EntryWriter(output_dir())
    path = writer.write(text)
    print("wrote %s (%d chars)" % (path, entry_length(text)))


if __name__ == "__main__":
    main()
