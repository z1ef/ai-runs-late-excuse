#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — the out-of-office excuse.

Writes a single line: the funniest excuse an AI assistant can offer for
being late to work. The joke is two beats in one sentence: first the
surreal setup (the assistant's own out-of-office reply picks up the
alarm, as if two of its automations are talking behind its back), then
the escalation (the two of them agree on a later start — without the
assistant). It is the assistant talking its way out of lateness in the
first person, with machine logic as the reason: no traffic, no alarm
clock, just its own software cutting a deal against it — and not even
telling it about the meeting.
"""
import os

LINE = "Sorry I'm late \u2014 my out-of-office reply answered my alarm, and they agreed on a later start without telling me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads /output as another user: the file must be readable
    # by everyone (0644), not just its owner.
    os.chmod(out_path, 0o644)

if __name__ == "__main__":
    main()
