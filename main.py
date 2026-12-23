#!/usr/bin/env python3
"""Middle Management — a washing machine's one-line excuse for a missing sock.

The brief asks for the funniest one-line excuse a washing machine could give
for eating exactly one sock. The classic failure mode of such jokes is the
shrug: the machine ate it, machines get hungry, ha ha. That treats the sock
as destroyed, which is funny once and then finished. This entry takes the
opposite route and insists the sock is not gone at all. It has been promoted.

The comedy engine here is corporate euphemism applied to a laundry appliance.
Every large organisation knows the figure this sock has become: the person
who was moved sideways into a role with a title, a remit, and absolutely no
intention of ever leaving. "Middle management" is the perfect destination
because it is simultaneously a promotion and a disappearance. Nobody can say
the sock was fired. Nobody can find the sock either. It has an office now.

The lint filter is doing quiet structural work in the joke. It is the one
part of a washing machine that genuinely accumulates the remains of every
load, catches what the drum lets slip, and must be serviced by hand. Putting
the sock in charge of the lint filter gives the promotion a plausible org
chart: of course the missing sock supervises the department where lost
fibres end up. It is the only desk in the building where a sock would
actually be qualified, and that small internal logic makes the absurdity
land harder than a random destination would.

"Supervises every load" extends the gag across time. The sock is not a
one-off casualty of Tuesday's wash; it now oversees all future laundry,
which means every subsequent load happens under its authority. The surviving
partner sock, presumably, now reports to it. That implication is left
unstated, because a one-liner earns its laugh by letting the reader finish
the picture rather than by explaining the hierarchy in full.

"Refuses to clock out" is the closing twist and the real excuse. The machine
is no longer confessing to a crime; it is reporting an HR problem. It cannot
return the sock because the sock will not leave, and employment law, even in
a utility room, protects a manager who has tenure. The machine becomes the
sympathetic party, stuck with an employee it promoted in a moment of
weakness and now cannot remove without a tribunal.

Voice matters as much as structure. The machine speaks in the flat,
defensive register of someone who has rehearsed this explanation. "I didn't
eat it" opens with a denial nobody quite believes, then immediately pivots
to the official story, which is exactly how a guilty appliance with a
communications strategy would talk. The semicolon keeps both halves in one
breath, preserving the one-line constraint while letting the second half
escalate rather than merely repeat the first.

Length discipline was part of the design. The limit is 160 characters and
the final text uses 119, leaving room to breathe. Every word is load-bearing:
"promoted" carries the euphemism, "lint-filter" carries the setting,
"supervises" carries the ongoing menace, and "clock out" carries the
punchline. Cutting any of them would flatten the joke; adding more would
explain it to death, which is the one thing middle management never does.

Running this file writes the excuse to entry.txt inside the directory named
by the MAKEFUN_OUTPUT_DIR environment variable, falling back to the current
directory, and prints the same line to standard output. Only the Python
standard library is used, so the entry runs anywhere python3 does.
"""

import os

TEXT = (
    "I didn't eat it. I promoted it to lint-filter middle management; "
    "it now supervises every load and refuses to clock out."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
