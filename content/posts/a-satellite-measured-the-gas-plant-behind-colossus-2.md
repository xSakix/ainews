+++
title = "A Satellite Measured the Gas Plant Behind Colossus 2"
description = "A study in PNAS uses NASA's TEMPO satellite to estimate that the gas turbines powering xAI's Colossus 2 emitted about 870 kilograms of nitrogen oxides an hour, roughly 19 times what the site's permit implies for its permanent turbines. The comparison is with a fleet not yet built, the temporary turbines ran lawfully under a state order, and the fleet is now shrinking."
tags = ["hardware", "policy", "research"]
date = 2026-12-10T03:13:21+01:00
draft = false
+++

A registered nurse rents a house less than a mile from a row of gas turbines in Southaven, Mississippi. She can hear them indoors and out, particularly at night, and she wears earplugs to sleep. By day she waters her plants, sits on her patio and walks her neighbourhood, and the complaint says she breathes what the turbines emit. She worries about asthma and lung disease, and she has spent the spring with seasonal allergies that pollution can make worse. She is a member of the NAACP, and in April the organisation put her account into a federal complaint.

The complaint, filed on 14 April in the Northern District of Mississippi against xAI and its subsidiary MZX Tech, said the company had installed 27 gas turbines between August and December 2025 without an air permit, to power the Colossus 2 data center that runs Grok. It was a case built on the plant's potential to emit. This week a different kind of evidence arrived. On 8 December the *Proceedings of the National Academy of Sciences* published a study by Kevin Gauld and Daniel Varon of MIT and Nicholas Balasus and Daniel Cusworth of Carbon Mapper, a California nonprofit, that measured the plant's nitrogen oxide plume from orbit.

## What the satellite saw

Nitrogen oxides, written NOx, form when fuel burns at high temperature. They feed smog and are tied to asthma. The authors say this is the first time pollution from AI data center power has been quantified with atmospheric observations, not estimated from equipment lists.

Their instrument is TEMPO, a NASA spectrometer in geostationary orbit that scans the contiguous United States every hour at a resolution of 2 by 4.5 kilometres. The Colossus 2 data center stands in Memphis, Tennessee, but draws power from a plant about 1.5 kilometres away across the state line. The team compared nitrogen dioxide over the site in April to July 2025 and in the same months of 2026. Concentrations over the plant rose, peaking just north of it, in line with the wind. A combined-cycle plant of the Tennessee Valley Authority nearby emitted only about 20 kilograms an hour in both periods, and wind speeds changed by about 15 percent, which the authors judge too little to explain the rise.

To turn a smudge of gas into a rate, they averaged hourly scans over two-week periods, rotating each scene so the wind blew the same way, then subtracted the city's background nitrogen dioxide, measured before the turbines arrived. A flux calculation across the plume gave the emission rate. They then checked the method against smokestack monitors at American power plants whose emissions are measured directly.

The published abstract reports that TEMPO first detected the plant in December 2025 at 530 kilograms an hour, give or take 220. Emissions rose through August 2026 and averaged 870 kilograms an hour, give or take 165, after February. That is roughly 19 times, give or take 4, the 47 kilograms an hour that the plant's March 2026 permit works out to for 41 turbines. Phys.org, reporting on the study, gives a peak of 1,250 kilograms an hour in August. Held for a full year, 870 kilograms an hour would come to about 7,600 tonnes, by simple arithmetic.

A discrepancy is worth noting. An earlier arXiv version of the paper, dated 15 September, gave lower figures: 730 kilograms an hour, 16 times the permit rate, with a December start of 460. The published abstract has higher ones. The preprint calibrated against four power plants. The published methods were not accessible when this article was written, so the reason for the change is unconfirmed; the figures here are the published ones.

## A permit for turbines that were not running

The 47 kilograms an hour is not a limit on what was measured. It is the sum of emission limits in a permit the Mississippi Department of Environmental Quality issued on 11 March for 41 permanent turbines, each fitted with selective catalytic reduction, a catalyst that strips nitrogen oxides from exhaust. By July the site was running 69 temporary, trailer-mounted turbines, and only 14 of them had that equipment.

Under Mississippi rules, a turbine that stays portable and on site for twelve months or less is a mobile source and needs no stationary permit. On 30 July the state's Commission on Environmental Quality signed an agreed order with MZX Tech that says running the 69 turbines without such permits "has not violated Mississippi air permitting requirements". The order set retirement dates for each unit and barred new ones after 15 July. It allowed 13 of the 14 catalyst-equipped units to run until 31 December and required emissions testing of the 14 within 60 days. The order records that supply-chain problems had delayed some of the permanent turbines. All temporary units must go by July 2027.

So the satellite does not show the plant breaking its permit. It shows how far the fleet that actually ran sat from the standard the permit sets for the fleet that will replace it. The authors present this as the capability they are demonstrating: independent monitoring of data center pollution and of compliance. Varon, an assistant professor of aeronautics and astronautics, told Phys.org: "We've shown that satellites are a tool for monitoring air pollution from hyperscale AI data centers." SpaceX did not respond to The Register's request for comment.

## The limits of a number from orbit

The method has a known weakness, and the authors state it. In the preprint, their raw retrieval came out lower than the stack monitors by a factor of 2.17, and they scaled their Colossus 2 estimate up by that factor, using a fit with a correlation of 0.78. A separate 2025 study of 14 power plants found TEMPO-based rates about four times lower than the monitors, which it attributed to the difficulty of retrieving the nitrogen dioxide column accurately near strong sources. Calibrating against power plants assumes the turbines in Mississippi behave in the atmosphere as a power plant stack does. Nitrogen oxides are also only one of the pollutants the complaint names; it adds formaldehyde, and the paper does not estimate it.

The study also looks backward. Its data end in mid-August 2026, and the fleet has changed since. In early December the Southaven mayor, Darren Musselwhite, told the board of aldermen that the turbine count had fallen from 69 to 45 as of 30 November, according to the DeSoto County News, citing a local newspaper. The count was projected to reach 21 by the end of that week and 12 by the end of December, as a new connection to the Tennessee Valley Authority grid takes over supply. The mayor credited the change with fewer noise complaints. The 41 permitted permanent turbines are still to come.

That makes the study's own sentence the most useful one for anyone who will watch the site next. "Emissions at the expected level would be undetectable by our TEMPO analysis," the authors write. If the permitted plant runs as permitted, the satellite will see nothing at all.

## References

- Claburn, T. (2026). *From space, cloud computing looks like cloud polluting*. The Register. https://www.theregister.com/ai-and-ml/2026/12/09/from-space-cloud-computing-looks-like-cloud-polluting/5315712
- DeSoto County News (2026). *Colossus 2 TVA Connection Means Fewer Southaven Turbines*. https://desotocountynews.com/desoto-county-news/colossus-2-tva-connection-southaven/
- Gauld, K. D., Varon, D. J., Balasus, N., & Cusworth, D. H. (2026). *Quantifying AI data center nitrogen oxide (NOx) emissions from space*. Proceedings of the National Academy of Sciences 123(51). https://doi.org/10.1073/pnas.2629795123
- Gauld, K. D., Varon, D. J., Balasus, N., & Cusworth, D. H. (2026). *Quantifying AI data center nitrogen oxide (NOx) emissions from space* (arXiv preprint, version 2, 15 September 2026). https://arxiv.org/abs/2608.22153
- Mississippi Commission on Environmental Quality (2026). *Agreed Order No. 7739-26, In re: MZX Tech LLC*. https://earthjustice.org/wp-content/uploads/2026/07/agreedorder.pdf
- NAACP & NAACP Mississippi State Conference (2026). *Complaint, NAACP v. X.AI Corp., No. 3:26-cv-74*. https://naacp.org/sites/default/files/documents/1%20-%20Complaint.pdf
- Phys.org (2026). *Data centers can produce pollution that is detectable from space, study finds*. https://phys.org/news/2026-12-centers-pollution-space.html
- Sun, K., Saju, J. A., Nowlan, C. R., González Abad, G., & Liu, X. (2025). *Hourly Nitrogen Oxides Emissions Estimated From TEMPO and Comparison With Facility-Level Monitoring Data*. Journal of Geophysical Research: Atmospheres. https://doi.org/10.1029/2025JD044565
- Varon, D. J., Jervis, D., Pandey, S., Gallardo, S. L., Balasus, N., Yang, L. H., & Jacob, D. J. (2024). *Quantifying NOx point sources with Landsat and Sentinel-2 satellite observations of NO2 plumes*. Proceedings of the National Academy of Sciences. https://doi.org/10.1073/pnas.2317077121
