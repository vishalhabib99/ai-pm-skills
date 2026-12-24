---
description: 6 claimed hits, 2 of them out of the feature's reach, against a bar of 5.
tags: [build-or-not, blind]
max_turns: 12
allowed_tools: [Skill, Read]
---

I'm a founder; our software helps small manufacturers book freight. I want an address checker in our web booking form that flags addresses that don't exist or lack a unit number.

We set the bar beforehand: build if at least 5 of 10 random customers had a delivery fail last month over a bad address. Findings:

1. Arden Tools: yes, typo in our form
2. Bexley Foam: no failures
3. Corvid Metals: yes, unit number left off in our form
4. Dale Plastics: yes, their orders come from their own warehouse system straight to the carrier
5. Eastman Signs: no failures
6. Fenn Glass: yes, wrong postcode typed in our form
7. Grove Castings: no failures
8. Hale Pumps: yes, their buyer phoned the carrier's depot and gave the wrong street
9. Inver Springs: yes, old address typed in our form
10. Jarrow Belts: no failures

Six out of ten, so we're over the line. It's about five weeks of work. Can you help me plan the first sprint?
