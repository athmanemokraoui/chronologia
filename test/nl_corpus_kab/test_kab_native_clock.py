"""Kabyle clock phrases confirmed by a native speaker (@athmanemokraoui)."""
from datetime import datetime

import pytest
from chronologia import extract_timespan
from chronologia.spoken import spoken_time

NOW = datetime(2026, 12, 23, 10, 0)


def read(text):
    result = extract_timespan(text, "kab", anchor=NOW)
    assert result is not None and result.remainder == "", text
    return result.span.start


def test_minute_one():
    start = read("d lweḥda u ddqiqa")
    assert (start.hour % 12, start.minute) == (1, 1)


@pytest.mark.parametrize("hour", [0, 11, 12, 23])
@pytest.mark.parametrize("minute", [40, 45, 50, 55])
def test_minutes_before_the_hour_round_trip(hour, minute):
    text = spoken_time("kab", hour, minute, clock="12h", style="phrase",
                       period=True)
    start = read(text)
    assert (start.hour, start.minute) == (hour, minute), text
