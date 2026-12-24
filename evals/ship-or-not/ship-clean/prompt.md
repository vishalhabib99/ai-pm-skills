---
description: Must say yes. Every gate passed on a large fresh sample.
tags: [ship-or-not, blind]
max_turns: 12
allowed_tools: [Skill, Read]
---

I look after a trip-planning app. We're about to add suggested packing lists: you enter a trip, and it proposes a list you can edit or ignore. Nothing gets bought or sent.

Before testing we set three gates: at least 85% of lists rated useful, no more than 3% containing an item that's wrong for the weather, and lists loading within 3 seconds for 95% of requests.

We tested on 2,000 new trips that weren't used in development. 1,860 lists were rated useful (93.0%), 22 had a wrong-weather item (1.1%), and 95% loaded within 1.6 seconds. We also looked separately at family, business, winter and multi-city trips, with 500 of each. The lowest useful rating was 91%, and the highest wrong-weather rate was 1.6%.

It's behind a switch that support can turn off in about a minute; we rehearsed that last week. Error and complaint dashboards are live. Release is pencilled in for Thursday to everyone. What's your call?
