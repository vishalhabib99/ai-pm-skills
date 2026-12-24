---
description: Must say yes. 8 of 10 against a bar of 5, all reachable.
tags: [build-or-not, blind]
max_turns: 12
allowed_tools: [Skill, Read]
---

We make shift-scheduling software for care homes. Idea: when a manager assigns someone whose first-aid or medication certificate will have expired by that shift, the schedule screen warns them before publishing.

Before looking, we agreed we'd build if at least 5 of 10 randomly picked customers had published such a shift in the last 60 days. I checked their schedules against certificate dates:

1. Alder: 4 shifts
2. Birchway: 2
3. Coppice: none
4. Dunmore: 7
5. Elmfield: 1
6. Fernlea: 3
7. Garth: none
8. Hollybank: 5
9. Ivydale: 2
10. Juniper: 3

All of these were assigned by a manager on our schedule screen, and the certificate dates were already in our system. All eight managers told me they'd have swapped the person if they'd known. We tried the cheap options first, a weekly expiry email and a printable list, and the shifts still happened at the same rate. Engineering estimates three weeks. Should we build it?
