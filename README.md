# cold-call-script

**A free Claude Code skill that writes a one-page phone script you can read live on a cold call, even if you only make a few calls a month.**

You tell your AI agent who you're calling and what happened before. It writes every line you might need, has a second AI review it, and hands you a one-page PDF.

![A filled sample script for a made-up company: four columns for the front desk, the assistant, the person you want, and voicemail](examples/sample-script.png)

*Every name, company and number in this sample is made up. The PDF is in [`examples/sample-script.pdf`](examples/sample-script.pdf).*

## What's on the page
One column for each person who might pick up:

1. **Front desk** (the receptionist or operator): how to ask to be put through, and a short answer to each question they ask.
2. **Assistant**: one ask for a meeting time, then the email for the invite.
3. **The person you want**: the opener, then a short answer for "Remind me who you are?", "Just email me", "I'm busy", "How much?" and "Not interested".
4. **Voicemail**: one message each for the person, the assistant and the front desk.

Across the top: the number, which phone-menu option to press, how to say every name, and the goal of the call.

## Why it's built this way
The first version was a dense card in small type that a part-time caller couldn't follow live. Each fix that made it usable is now a rule in `SKILL.md`. The rules also lean on Gong's study of 300M+ recorded cold calls:

- **Give context before you ask anything.** "Did I catch you at a bad time?" was the worst opener Gong measured, at 2.15%. The permission-based opener, which leads with context, owns that it's a cold call and then asks for permission, scored 11.18%. The opener this skill writes follows the same order: context first, then permission.
- **Expect the front desk.** Going through a gatekeeper (anyone who screens calls for the person you want) cut the chance of a meeting by 39%. So the front desk gets its own column, adapted from the "Triple Bypass" by 30 Minutes to President's Club: ask to be put through, answer only what they ask, and point to the earlier contact.
- **Answer the first "no" once, calmly.** The median successful call lasted 4.8 minutes and handled about 2 objections. If they say no again, let it go.
- **Never trust the first draft.** Every version goes to a separate reviewer that is told the caller isn't a professional.

These numbers show links between what callers said and how calls went. They don't prove cause.

## Install (Claude Code)
1. Copy this folder to your skills folder:
   ```
   git clone https://github.com/coding-island-js/cold-call-script ~/.claude/skills/cold-call-script
   ```
2. In any project, ask Claude for a "call script". Give it the person's name and title, the number, what happened before (emails, calls) and the goal of the call.
3. Claude asks for anything missing, fills `template.html`, has it reviewed, prints it to a PDF and opens it.

The PDF step uses headless Microsoft Edge on Windows, or headless Chrome on Mac and Linux. Any browser's Print to PDF works too.

Other agents: `SKILL.md` is plain Markdown, so any agent that can read a file, write HTML and print a page can follow it.

## Files
- `SKILL.md`: the steps and rules the agent follows.
- `template.html`: the one-page layout, with `{{PLACEHOLDERS}}`.
- `examples/`: the made-up sample above, and `fill.py`, which fills the template from it.

## Credits
- Gong and 30 Minutes to President's Club, "How to Master Cold Calls", built on 300M+ recorded calls:
  https://www.gong.io/files/gong-guide-how-to-master-cold-calls.pdf
- 30 Minutes to President's Club, the "Triple Bypass" for front desks:
  https://www.30mpc.com/newsletter/3-steps-to-bypass-the-gatekeeper-on-a-cold-call

Made by Raj ([@codingraj](https://x.com/codingraj)). MIT license.
