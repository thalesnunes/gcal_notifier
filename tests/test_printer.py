from datetime import date, datetime, timezone

from gcal_notifier.event_printer import SimpleGCalendarPrinter


def test_agenda_includes_overnight_events_but_excludes_midnight_end():
    first = date(2025, 1, 31)
    second = date(2025, 2, 1)
    start = datetime(2025, 1, 31, 23, 30, tzinfo=timezone.utc)
    overnight = {"start": start, "end": datetime(2025, 2, 1, 0, 30, tzinfo=timezone.utc)}
    until_midnight = {"start": start, "end": datetime(2025, 2, 1, tzinfo=timezone.utc)}
    printer = SimpleGCalendarPrinter([overnight, until_midnight], {}, {}, (first, second))

    printer.add_events_agenda(printer.events)

    assert printer.agenda == {first: [overnight, until_midnight], second: [overnight]}
