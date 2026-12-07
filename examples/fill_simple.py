# Fills template_simple.html with the made-up example from sample-research.md. Every name and number is invented.
import pathlib, re
v = {
 "BATCH_NAME": "Harbor Dental (sample)", "COMPANY": "Harbor Dental Group", "COMPANY_SHORT": "Harbor",
 "PHONE_NUMBER": "(555) 010-0142",
 "PROSPECT_FULL_NAME": "Dana Whitfield", "PROSPECT_FIRST_NAME": "Dana", "PROSPECT_TITLE": "COO",
 "WHERE_THE_NAME_CAME_FROM": "from their \"Our team\" page; say DAY-nuh WIT-feeld",
 "WHAT_THEY_DO": "Three dental offices. They're hiring someone to fill schedule gaps.",
 "BEST_TIME": "7:30 to 8:00 AM, before the first patient.",
 "BEST_GOAL": "20 minutes by phone, Wed at 10 or Thu at 2.", "NEXT_BEST_GOAL": "a time to call back.",
 "AT_LEAST_GOAL": "OK to email Dana.",
 "CALLER_NAME": "Sam Rivera",
 "PRIOR_CONTACT_ONE_LINE": "I emailed Dana on November 18th about filling Monday cancellations.",
 "CALLER_COMPANY_ONE_LINE": "Brightline. We fill last-minute cancellations for dental offices.",
 "HONEST_SELLING_ANSWER": "Yes, I am. It's a free two-week trial, and I'll keep it short.",
 "HIM_HER_THEM": "her", "HE_SHE_THEY": "she", "PICKS_PICK": "picks",
 "WHO_I_AM_ONE_LINE": "I'm with Brightline. I emailed you on November 18th.",
 "PROOF_LINE": "Last year I set up a text-message waitlist for an orthodontist office. They filled 41 of 50 cancelled slots in a month.",
 "OFFER_LINE": "I saw you're hiring someone to fill schedule gaps. I'm offering two or three practices a free two-week trial this month.",
 "ASK_WITH_TWO_TIMES": "Could I get 20 minutes with you by phone? Wednesday at 10 or Thursday at 2?",
 "CONTEXT_LINE": "You might not remember it.",
 "SMALL_ASK": "20 minutes by phone",
 "REPLY_1": "\"What's the catch?\"", "ANSWER_1": "\"No catch. If it works, you keep it and we talk price. If not, you stop.\"",
 "REPLY_2": "\"We already have a recall list\"", "ANSWER_2": "\"Good, we work from it. The hard part is reaching people the same morning.\"",
 "ONE_CLARIFYING_QUESTION": "Is that because cancellations are under control, or just the timing?",
 "SHARED_HISTORY_ONE_LINE": "I emailed you on November 18th about Monday cancellations.",
 "PROOF_LINE_SHORT": "Last year an orthodontist office I worked with filled 41 of 50 cancelled slots in a month.",
 "CALLER_PHONE": "(555) 010-0199",
}
here = pathlib.Path(__file__).parent
html = (here.parent / "template_simple.html").read_text(encoding="utf-8")
for k, val in v.items():
    html = html.replace("{{" + k + "}}", val)
left = re.findall(r"{{[A-Z_0-9]+}}", html.split("-->", 1)[1])
assert not left, left
(here / "sample-simple.html").write_text(html, encoding="utf-8")
