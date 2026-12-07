# cold-call-script

**A free skill for Claude Code that researches a business phone call, then gives you a one-page call sheet you can read live, even if you've never made a cold call.**

You tell your AI agent who you're calling and what happened before. The agent does the homework, writes every line you might need, has a second AI review it, and hands you a PDF.

![Research first, then a one-page call sheet, reviewed before you dial](examples/how-it-works.png)

## Who it's for
People who have to make a few business calls and don't do it for a living: founders, consultants, freelancers, engineers doing their own sales, anyone following up on an email with a phone call.

If you call all day, you already have this in your head. If you make five calls a month and dread each one, this is for you.

## What you get

### 1. A research brief, before any script is written
The agent checks:
- **What really went out.** The actual email in your Sent folder, not what your CRM or tracker says.
- **Replies, and whether you landed in spam.** If you might have, the sheet gets an "I never saw your email" answer.
- **Their world.** Their website, their job posts (a job post tells you what they pay people to do), past notes.
- **Your matching proof.** Your real experience that fits their world, in their words, so you never undersell yourself.
- **Past calls.** What worked and where it stalled.
- **A goal ladder.** Best (the meeting), next best (a time to call back), at least (an OK to email).

See the made-up example: [`examples/sample-research.md`](examples/sample-research.md).

### 2. A one-page call sheet per person
Four numbered steps, in the order a call actually goes:
1. **If the front desk answers:** how to ask to be put through, and a short answer to each question they ask.
2. **When you reach the person:** a 20-second opener, one line of proof, the offer and the ask with two times.
3. **If they say...:** the replies you'll most likely hear ("Just send me an email", "What's the catch?", "I'm busy", "Not interested") with one short answer each.
4. **If you get voicemail:** one message, with your number said twice.

Plus what to do after the call: one line to your agent, one follow-up email, then stop.

![A filled call sheet for a made-up dental group](examples/sample-simple.png)

*Every name, company and number in the samples is made up.* PDF: [`examples/sample-simple.pdf`](examples/sample-simple.pdf).

There's also a four-column layout (front desk, assistant, the person, voicemail side by side) for calls with a known assistant or a longer history: [`examples/sample-four-column.png`](examples/sample-four-column.png).

### 3. A review before you see it
A second AI reads every version as the front desk, the decision-maker, a coach who trains part-time callers, and a fact checker. You only see the reviewed version.

## Why it's built this way
The first sheet was a wall of 9-point text that its own caller couldn't follow live. Every fix since then is a rule in [`SKILL.md`](SKILL.md). Some come from real calls, and some come from research:

- **Give context before you ask anything.** In Gong's study of 300M+ recorded cold calls, "Did I catch you at a bad time?" was the worst opener measured, at 2.15%. The permission-based opener (context first, then ask for permission) scored 11.18%, about 5 times better.
- **Plan for the front desk.** Going through a gatekeeper (anyone who screens calls) cut the chance of a meeting by 39%. So the front desk gets its own step, adapted from the "Triple Bypass" by 30 Minutes to President's Club.
- **Answer the first "no" once, calmly.** The median successful call lasted 4.8 minutes and handled about 2 objections. If it's still no, let it go.
- **Every voicemail has proof and an ask.** A first real voicemail with neither is how that rule got written.
- **Don't interview them on the phone when you want a meeting.** Go straight to the offer. Questions belong in the meeting.
- **Never undersell.** When they ask "Have you done this for us?", answer with your real matching experience, not "not yet".

Gong's numbers show links between what callers said and how calls went. They don't prove cause.

## Install (Claude Code)
1. Clone it into your skills folder:
   ```
   git clone https://github.com/coding-island-js/cold-call-script ~/.claude/skills/cold-call-script
   ```
2. In any project, ask Claude for a "call script" or "call sheet". Give it the person's name and title, the number, what happened before (emails, calls) and what you want from the call.
3. Claude researches, asks for anything missing, fills the template, has it reviewed, prints it to a PDF and opens it.

The PDF step uses headless Microsoft Edge on Windows, or headless Chrome on Mac and Linux. Any browser's Print to PDF works too.

**Other agents:** `SKILL.md` is plain Markdown. Any agent that can read files, write HTML and print a page can follow it.

## Files
- `SKILL.md`: the steps and rules the agent follows.
- `template_simple.html`: the one-page-per-person call sheet (default).
- `template.html`: the four-column layout (backup).
- `examples/`: the made-up research brief, both filled samples (HTML, PDF, PNG), and the scripts that fill them.

## Credits
- Gong and 30 Minutes to President's Club, "How to Master Cold Calls", built on 300M+ recorded calls: https://www.gong.io/files/gong-guide-how-to-master-cold-calls.pdf
- 30 Minutes to President's Club, the "Triple Bypass" for front desks: https://www.30mpc.com/newsletter/3-steps-to-bypass-the-gatekeeper-on-a-cold-call
- Luke Pierce's list of AI-selling objections: https://x.com/lukepierceops/status/2129925141681537393
- A summary of Alex Hormozi's lead playbook (after-call follow-up): https://x.com/Suprva02/status/2129839199620849986

Made by Raj ([@codingraj](https://x.com/codingraj)). MIT license. Issues and pull requests welcome.
