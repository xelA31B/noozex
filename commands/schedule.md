---
description: "Set up automatic re-checks of your ideas on a schedule you choose"
---
Set up a recurring Noozex re-check.

1. Ask the user, in one message, to choose:
   - frequency (weekly / every 2 weeks / monthly / quarterly), with monthly recommended;
   - day and time, with their time zone;
   - what to re-check (ideas that are due / the whole cache / the whole portfolio);
   - delivery (report in this chat, a file in ./noozex/reports/, or another channel they have connected).
2. Create the schedule with the scheduling tool available in this environment
   (for example a scheduled task / routine). Its prompt must be self-contained:
   "Run the noozex recheck skill for <scope> in <folder>. Do not change scores — only report
   what changed and update check dates. Deliver the report via <delivery>."
3. Create it only after the user confirms. Confirm in one line: when it runs, what it checks, where the report goes, and that they can change or cancel it at any time.

If no scheduling tool is available, say so and offer to run `/noozex:recheck due` manually instead.

Reply in the language of the user's request.
