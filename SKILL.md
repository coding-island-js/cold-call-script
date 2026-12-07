---
name: cold-call-script
description: Build a one-page phone call script that a part-time caller can follow cold - one column per person you might reach (front desk, assistant, the prospect, voicemail), with every line written out, reviewed before the caller sees it. Use for any business phone call to someone who does not know you well, in any repo (partner sales calls, consulting outreach, follow-ups on an email). Triggers - "call script", "call card", "cold call", "calling", "front desk", "gatekeeper", "voicemail script", "who do I call", "what do I say when I call".
---

# Cold call script

## What this skill makes
One landscape page, printed to PDF, that the caller can read live on the phone without studying it first.
The page has four columns, one for each person the caller might reach:

| Column | Who answers | What the column holds |
|---|---|---|
| 1. Front desk | A receptionist or operator (the "gatekeeper": anyone between you and the person you want) | The ask to be put through, and a short answer to each question they ask |
| 2. Assistant | A named assistant or scheduler, if you know one (if not, title the column "Notes", delete its two ask rows, and keep the Never box and background there) | One ask for a meeting time, then getting the email for the invite |
| 3. Prospect | The person you actually want (the "prospect") | The opener, then a short answer for each likely reply |
| 4. Voicemail | A recording | One voicemail for the prospect, one for the assistant, one message for the front desk |

A strip across the top holds the phone number, the phone-menu tip, how to say every name ("Say it"), and the goal.
The page also holds a red "Never" box, a two-line background, and "After: tell Claude what happened."

## Why it is built this way
The first version of this script was a dense one-page card in 9pt type. The caller, a part-timer who makes a handful
of calls, said he could not follow it cold, and pushed back six times in one morning before it was usable. Each
pushback is now a rule below.

## Step 1: gather the inputs (ask only for what is missing)
- **Who:** full name, title, company, and how to say the name.
- **Number:** and whether it is a direct line or a main line. A main line means you will get the front desk.
- **Prior touches:** every earlier email, call and voicemail, with its date and where the record lives (email,
  recording, CRM). Never write that someone said or promised something without that record.
- **The goal:** what the client or partner wants from this call, in their words, with the message it came from.
- **Pronunciations:** of the caller's company, the partner's name, the prospect, and any assistant.
- **Phone menu:** if a past recording shows the menu, note which option to press and which to avoid.

## Step 2: write the lines
**Opener for the prospect** (column 3), in this order, said straight through:
1. Name and company.
2. One line on what the company does, in plain words. A busy person will not remember an email.
3. Their own prior contact, naming their hospitals, accounts or project. This tells them it is not a random call.
4. The reason for the call.
5. Only then a question.
Never open with "Do you have a minute?" or "Did I catch you at a bad time?" before giving the reason.

**Front desk** (column 1), adapted from the "Triple Bypass" by 30 Minutes to President's Club. 30MPC's version holds
back your company name; this one gives it, because the caller usually has a prior contact to point to:
1. Slide by: "Hi, this is [name]. Could you put me through to [full name], please?" Use the full name, since there
   may be two people with that first name. Then stop.
2. Answer only what they ask, short. "Who's calling?" gets name and company, nothing more.
   "What's this about?" gets one plain sentence on what you do plus the prior contact, ending in a question.
3. Lean on the prior contact: the assistant who offered to help, the email you sent.
Also write: a short line for when they ask "what's it about?" a second time, a line to ask for the assistant or a
direct line, and a recovery line if the menu sends you to the wrong person ("Sorry, wrong extension...").
Never pitch to the front desk. Never say the prospect asked you to call unless they did.

**Prospect replies** (column 3), one short answer each: "Yes" (two discovery questions, then book the next call),
"Remind me who you are?", "Just email me" (agree, then still offer two times), "I'm busy" (offer two times),
"How much?" (only if the caller is not the one who prices; send the question to whoever owns price),
"Not interested" (one calm question, then thank them).
Rule printed on the page: the first "no" is usually a reflex. Answer it once. If they say no again, let it go.

**Voicemail** (column 4): one only. Say what you do in one line, name the prior contact, the reason, and the number
twice.

**Every line:** short, plain, easy to say aloud by someone who is not a professional caller. Each answer ends on a
question when it can. Offer two specific times, not "sometime".

## Step 3: lay it out
Use `template.html` in this folder. Fill every `{{PLACEHOLDER}}`. Keep it to one landscape page: widen the busiest
column, move the Never box and background into the column with the most space, and shrink type no lower than 9.5pt.
Longer background (history, extra questions, sources) goes in a separate backup file, never on the script page.

## Step 4: review gate (every version, no exceptions)
Never check a version yourself to save time. Each version, including a one-line change, goes to one reviewer agent
(model: sonnet) before the caller sees it. Give the reviewer, inline:
- The script text and a rendered image of the page.
- **Who is calling:** a part-time caller who makes only a handful of these calls and may read the page cold.
- The source facts (the only facts allowed), with dates.
The reviewer runs all passes in one go:
1. A veteran cold caller who coaches part-time callers: will each column get the caller to the next step?
2. The prospect and the front desk as listeners: anything odd, salesy or presumptuous?
3. Fact check: every claim against the source facts.
4. Read it cold: can a non-expert say every line aloud? Which likely situations are missing?
Apply the fixes, then show the caller only the reviewed version, with a one-line note of what the review changed.

## Step 5: render and hand over
Print to PDF with headless Microsoft Edge, check the page count, look at a rendered image, then open the PDF:
```
msedge --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="<out>.pdf" "file:///<path>.html"
```
On macOS or Linux, use headless Chrome the same way (`google-chrome --headless --disable-gpu --no-pdf-header-footer
--print-to-pdf="<out>.pdf" "file:///<path>.html"`), or any browser's own Print to PDF.
Tell the caller to refresh the PDF (F5) if an older copy is open. After the call, log what happened wherever the
project keeps its contact history.

## Sources
- Gong, "How to Master Cold Calls" (300M+ recorded calls, made with 30 Minutes to President's Club):
  https://www.gong.io/files/gong-guide-how-to-master-cold-calls.pdf and
  https://www.gong.io/blog/the-best-and-worst-cold-call-openers-backed-by-data-from-300m-calls
  - "Did I catch you at a bad time?" had a 2.15% success rate, the worst opener measured.
  - The permission-based opener (lead with context, own that it is a cold call, then ask for permission) had an
    11.18% success rate, about 5x the worst opener. The top opener, "Heard the name tossed around?", had 11.24%.
  - Going through a gatekeeper cut the chance of a meeting by 39%.
  - The median successful call lasted 4.8 minutes, enough to handle about 2 objections.
  - Leaving a voicemail nearly doubled the email reply rate (2.73% to 5.87%), but lowered later connect rates.
  - These are correlations from cold calls, not proof of cause.
- 30 Minutes to President's Club, "3 Steps to Bypass the Gatekeeper on a Cold Call" (the Triple Bypass):
  https://www.30mpc.com/newsletter/3-steps-to-bypass-the-gatekeeper-on-a-cold-call
