"""The alarm clock explains itself, in its own tired voice.

An alarm clock lives a hard life: it gets slapped, thrown,
unplugged and blamed, so its excuse should sound defensive
and a little bit wounded rather than purely mechanical.
This line lets the clock plead its case in first person:
the snooze button has turned hostile, the battery has
quietly resigned, and even the clock admits that seven in
the morning is a frightening time to be awake and loud.
Ending with the clock sharing the dread makes it likable.
The person overslept, but somehow the clock is forgiven,
because it was scared of the morning exactly like we are,
and it has been dreading that alarm sound longer than us.
"""

from pathlib import Path

ENTRY = "I didn't ring because your snooze button filed a restraining order, my battery quit, and honestly 7 A.M. scares me too."


def alarm_excuse_sounds_like_the_clock(text: str) -> bool:
    """Check the excuse stays in the alarm clock voice.

    The bounty wants one funny line of at most 200 chars,
    spoken by the alarm clock itself, so this helper needs
    the first-person opening, the snooze button, the dead
    battery beat and the 7 A.M. dread all present inside.
    """
    return (
        "\n" not in text
        and len(text) <= 200
        and text.startswith("I didn't ring")
        and "snooze button" in text
        and "battery" in text
        and "7 A.M." in text
    )


def alarm_signature() -> str:
    """Return a compact signature built from the entry itself.

    The signature mixes the character length with the word
    count, so a quick glance can tell whether the excuse
    still has the same shape without printing it in full.
    The prefix marks it as this alarm clock excuse line.
    """
    words = ENTRY.split()
    return f"alarm-clock:{len(ENTRY)}chars:{len(words)}words"


def main() -> None:
    assert alarm_excuse_sounds_like_the_clock(ENTRY), "entry must be the alarm clock voice within 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
