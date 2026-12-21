#!/usr/bin/env python3
"""Regenerates the README's animated terminal SVGs:

  assets/terminal.svg        the window at the top (TERMINAL below)
  assets/cmd-<name>.svg      one typed command per section heading (HEADINGS)

Edit the lists below, then run from the repository root:
  python3 scripts/gen-terminal.py
"""
from xml.sax.saxutils import escape

PROMPT = "nabeem@infra:~$ "
FS, LH, CW = 14, 22, 8.43   # font size, line height, monospace advance (0.602em)
TYPE = 0.055                # seconds per typed character
PAUSE = 0.45                # after a command, before its output
GAP = 0.18                  # between output lines

TERMINAL = [
    ("cmd", "whoami"),
    ("out", "Staff Site Reliability Engineer, 6+ years keeping production up"),
    ("out", "from bare-metal datacenters to Kubernetes, AWS and GPU inference."),
    ("cmd", "cat fun-fact.txt"),
    ("out", "Athlete and fitness enthusiast at heart; computer science engineer by profession."),
]

# file name -> command typed in that section's heading
HEADINGS = {
    "projects": "cd projects/",
    "skills": "ls skills/",
    "certs": "ls -l certs/",
}

STYLE = '''<style>
text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono","DejaVu Sans Mono",monospace;font-size:14px;fill:#c9d1d9;white-space:pre}
.p{fill:#3fb950;font-weight:600}.h{fill:#8b949e;font-size:12px}
</style>'''


def typed(i, x, y, text, begin, dur):
    """A clip that widens over `dur`, revealing `text` like typing."""
    w = len(text) * CW + 2
    clip = (f'<clipPath id="c{i}"><rect x="{x:.1f}" y="{y-16}" width="0" height="{LH}">'
            f'<animate attributeName="width" from="0" to="{w:.1f}" begin="{begin:.2f}s" '
            f'dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
    body = f'<text x="{x:.1f}" y="{y}" clip-path="url(#c{i})">{escape(text)}</text>'
    return clip, body


def prompt(x, y, begin):
    return (f'<text x="{x}" y="{y}" class="p" opacity="0">{escape(PROMPT)}'
            f'<set attributeName="opacity" to="1" begin="{max(begin, 0):.2f}s" fill="freeze"/></text>')


def cursor(x, y, begin, repeat="indefinite"):
    return (f'<rect x="{x:.1f}" y="{y-13}" width="8" height="16" fill="#c9d1d9" opacity="0">'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" '
            f'begin="{begin:.2f}s" repeatCount="{repeat}"/></rect>')


def terminal(path):
    x0, y0, w = 24, 64, 860
    px = x0 + len(PROMPT) * CW
    defs, body = [], []
    t = 0.6
    for i, (kind, text) in enumerate(TERMINAL):
        y = y0 + i * LH
        if kind == "cmd":
            dur = max(len(text) * TYPE, 0.25)
            clip, txt = typed(i, px, y, text, t, dur)
            defs.append(clip)
            body += [prompt(x0, y, t - 0.25), txt]
            t += dur + PAUSE
        else:
            body.append(f'<text x="{x0}" y="{y}" opacity="0">{escape(text)}'
                        f'<animate attributeName="opacity" from="0" to="1" begin="{t:.2f}s" '
                        f'dur="0.2s" fill="freeze"/></text>')
            t += GAP
    end = t + 0.2
    cy = y0 + len(TERMINAL) * LH
    body += [prompt(x0, cy, end), cursor(px, cy, end)]
    h = cy + 18
    alt = " ".join(("$ " + x if k == "cmd" else x) for k, x in TERMINAL)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">',
         f'<title id="t">nabeem@infra terminal</title><desc id="d">{escape(alt)}</desc>', STYLE,
         f'<rect width="{w}" height="{h}" rx="10" fill="#0d1117" stroke="#30363d"/>',
         f'<path d="M0 10a10 10 0 0 1 10-10h{w-20}a10 10 0 0 1 10 10v20H0z" fill="#161b22"/>']
    s += [f'<circle cx="{20+k*18}" cy="15" r="5.5" fill="{c}"/>'
          for k, c in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"])]
    s.append(f'<text x="{w/2}" y="19" text-anchor="middle" class="h">nabeem@infra: ~</text>')
    s += ["<defs>", *defs, "</defs>", *body, "</svg>"]
    open(path, "w").write("\n".join(s) + "\n")
    print(f"{path}: {end:.1f}s, {w}x{h}")


def heading(path, cmd):
    x0, y, h = 14, 25, 38
    px = x0 + len(PROMPT) * CW
    w = round(px + (len(cmd) + 1) * CW + 14)
    begin = 0.8
    dur = max(len(cmd) * TYPE, 0.25)
    clip, txt = typed(0, px, y, cmd, begin, dur)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(cmd)}">',
         f'<title>{escape(cmd)}</title>', STYLE,
         f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="8" fill="#0d1117" stroke="#30363d"/>',
         f'<defs>{clip}</defs>', prompt(x0, y, 0), txt,
         # a few blinks after typing, then the cursor goes away
         cursor(px + len(cmd) * CW + 2, y, begin + dur + 0.1, "3"),
         "</svg>"]
    open(path, "w").write("\n".join(s) + "\n")
    print(f"{path}: {w}x{h}")


if __name__ == "__main__":
    terminal("assets/terminal.svg")
    for name, cmd in HEADINGS.items():
        heading(f"assets/cmd-{name}.svg", cmd)
