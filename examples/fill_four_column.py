# Fills template.html with a made-up example. Every name, company and number here is invented.
import pathlib
v = {
 "PROSPECT_FULL_NAME": "Dana Whitfield", "PROSPECT_FIRST_NAME": "Dana",
 "PROSPECT_PRONUNCIATION": "DAY-nuh WIT-feeld", "PROSPECT_COMPANY": "Harbor Dental Group (COO)",
 "CALL_DAY_AND_WINDOW": "Tue 9-11am", "PHONE_NUMBER": "(555) 010-0142",
 "PHONE_MENU_TIP": "press 0 for the operator, not 2 (billing)",
 "PRONUNCIATIONS": "Brightline = BRITE-line; Priya = PREE-yuh",
 "GOAL": "a 20-minute call with Dana this week",
 "CALLER_NAME": "Sam Rivera", "CALLER_COMPANY": "Brightline", "CALLER_ROLE": "I run partnerships at Brightline",
 "ONE_LINE_WHAT_WE_DO": "We fill last-minute cancellations for dental offices.",
 "PRIOR_CONTACT_SHORT": "replied to our email on Nov 18",
 "PRIOR_CONTACT_VERY_SHORT": "Dana's reply to our email",
 "PRIOR_CONTACT_WITH_SPECIFICS": "You replied on Nov 18 that Mondays are your worst day for cancellations",
 "HIM_HER_THEM": "her", "HIS_HER_THEIR": "her", "HE_SHE_THEY": "she",
 "ASSISTANT_NAME": "Priya", "ASSISTANT_PRIOR_CONTACT": "offered to help find a time",
 "MEETING_LENGTH": "20 minutes", "TWO_TIMES": "Wednesday at 10 or Thursday at 2",
 "NEVER_LIST": "pitch the front desk; say Dana asked us to call; guess at price; argue with a second no.",
 "BACKGROUND_TWO_LINES": "Dana replied to one email on Nov 18. Priya offered to help schedule on Nov 20. No call yet.",
 "DISCOVERY_QUESTION_1": "How do you fill a Monday cancellation today?",
 "DISCOVERY_QUESTION_2": "Roughly how many open chairs is that in a typical week?",
 "NEXT_STEP_LINE": "That's exactly what we'd walk through.",
 "PRICE_ANSWER": "It depends on your number of chairs. I'll bring an exact number to the 20 minutes.",
 "ONE_CLARIFYING_QUESTION": "Is that because Mondays are covered now, or is it just not the right time?",
 "CALLER_PHONE": "(555) 010-0199",
}
here = pathlib.Path(__file__).parent
html = (here.parent / "template.html").read_text(encoding="utf-8")
for k, val in v.items():
    html = html.replace("{{" + k + "}}", val)
import re
left = re.findall(r"{{[A-Z_]+}}", html.split("-->", 1)[1])
assert not left, left
(here / "sample-four-column.html").write_text(html, encoding="utf-8")
