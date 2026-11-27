# The World in One Day — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kenz2829/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kenz2829/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One program, one picture: the whole world's news for **Friday 27 November 2026** on a single 1024×1024 broadsheet. Thirty-five real stories from all seven regions, six headline numbers, a world map pinning where each big story happened, and a digest of the rest. Made for the make.fun open bounty `news-image-20261127` ($100 USDC prize pool, shared by the top 50).

## Running it

```sh
python3 -P -s main.py
```

That writes `output/entry.png` — or `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set. Nothing else is needed: the program uses only the Python standard library, touches no network, reads no outside files, and always produces the same bytes.

## What's on the page

- **Masthead** — the date in huge pixel type, with a strip of six key numbers underneath: Brent $97.71 • Gold $3,565 • Nikkei +2.1% • Ebola 12,021 cases • NZ 1 seat short • Kuwait 2 killed.
- **Three feature cards** — Iran's denial over the Kuwait drone deaths, the EU summit ending early with the Ukraine loan stalled, and China's market pledge sending chip shares soaring. Each has its own hand-drawn scene.
- **Eight medium cards** — the ECB picking de Cos, Thanksgiving storms, Ebola passing 12,000 cases, New Zealand's coalition one seat short, Hamas weighing its Gaza response, partners rejecting the US tariff plan, Bangladesh factory shutdowns, and UNCTAD's zero sea-trade growth call.
- **A world map** — eleven numbered pins marking Kuwait City, Brussels, Beijing, Frankfurt, New York, Goma, Wellington, Gaza, Washington, Dhaka and Geneva, with a legend counting stories per region (Americas 5, Europe 9, Middle East 7, Asia-Pacific 8, Africa 3, Oceania 1, World 2).
- **A digest** — stories 12–35 in two columns, headline plus one line each.
- **A footer** — the sourcing note: every story happened or was first reported on Friday 27 November 2026, and contested claims are marked as claims.

The look is an ivory broadsheet in navy and gold. All artwork is drawn by the program itself — flat vector shapes, no photos — and the type is a hand-built 5×7 pixel font, so the lettering is chunky by design rather than anti-aliased.

## The 35 stories

| # | Headline | One line | Source |
|---|----------|----------|--------|
| 1 | Iran denies Kuwait drone deaths | Tehran denies role as Italy mourns two technicians killed in Kuwait. | Reuters |
| 2 | EU summit ends early, loan stalls | Leaders fail to agree budget; 24 states back 45bn euro Ukraine loan. | Reuters |
| 3 | China vows support, chips soar | Beijing pledges market backing; chip shares surge as stocks rally. | Reuters |
| 4 | ECB picks de Cos as next chief | Eurozone governments choose Spaniard to succeed Lagarde at ECB. | Reuters |
| 5 | Thanksgiving storms cut power | Storms flood US states, cut power and postpone Macy's 100th parade. | AP |
| 6 | Ebola passes 12,000 cases | Congo outbreak hits 12,021 cases and 5,904 deaths; fighting disrupts aid. | AP |
| 7 | NZ coalition one seat short | Final count leaves ruling bloc on 65 of 130 seats; Opportunity Party decides. | AP |
| 8 | Hamas weighs Gaza response | Group consults factions as Katz threatens to displace one million Gazans. | AP |
| 9 | US partners reject tariff plan | China, Japan and others reject US case for tariffs on 14 economies. | AP |
| 10 | Bangladesh factories shut over pay | 400 plants shut as workers reject 17,000 taka monthly minimum wage. | multimedianews |
| 11 | UN sees zero sea-trade growth | UNCTAD projects no growth in maritime trade in 2026; it carries 80% of goods. | UNCTAD |
| 12 | Houthi drone hits Saudi refinery | One Nepali worker killed at Jazan; output halted. | Reuters |
| 13 | Saudi hits 50 Houthi targets | Riyadh says jets hit sites in Sanaa and Saada. | multimedianews |
| 14 | Russia fires 155 drones at Ukraine | Kyiv says Russia fired 155 drones; one killed. | Kyiv Post |
| 15 | Zelenskyy warns of mass strike | Kyiv says Russia readies strike on energy sites. | Reuters |
| 16 | Trump urges Putin to end war | Trump says he pressed Putin to stop aggression. | thebilig |
| 17 | North Korea halts aid to Russia | Pyongyang reportedly suspends military aid. | 10things.news |
| 18 | Britain calls 100,000 veterans | UK contacts veterans over military readiness. | 10things.news |
| 19 | Serbia sets Dec 27 election | Vote set after Vucic resigned in September. | multimedianews |
| 20 | UK court convicts train stabber | Williams guilty of attempted murder of 14. | multimedianews |
| 21 | Turkey ratifies Mecca defence pact | Attack on one member counts as attack on all. | Reuters |
| 22 | Saudi strike kills 11 in Taiz | Houthis say homes hit; most dead are children. | IANS |
| 23 | Kurds protest Baghdad takeover | Thousands rally in Irbil over oil and borders. | AP |
| 24 | Pakistan convoy blast kills 4 | Bomb hits army convoy in Balochistan; 7 hurt. | IANS |
| 25 | Karachi collapse toll hits 7 | More bodies found; 14 still missing in rubble. | YouTube roundup |
| 26 | Bangkok oil blast hurts 7 | Blast and fire at depot force residents to flee. | AP |
| 27 | China warns on US tariffs | Beijing reserves right to act over tariff plans. | Guardian |
| 28 | India-US trade deal nears done | Goyal says agreement is close to completion. | World Pulse 360 |
| 29 | Nvidia halts SE Asia shipments | Firm stops server shipments, FT reports. | FT |
| 30 | Hungary opens secret police files | Budapest opens files; finger-pointing begins. | TFI |
| 31 | Niger gunmen kill 30 | Gunmen kill 30 and burn homes in Niger State. | multimedianews |
| 32 | Cairo tanker driver detained | Prosecutors hold driver after fire killed 31. | YouTube roundup |
| 33 | UK net migration falls to 77,000 | Net migration drops to 77,000, figures show. | thebilig |
| 34 | Marc Marquez to retire | MotoGP great to quit after 2026 season. | Reuters |
| 35 | Black Friday shoppers hunt deals | US shoppers hunt bargains as budgets bite. | World Pulse 360 |

## Date checks — what was left out on purpose

- The Kuwait drone strike itself happened on Thursday; the Friday news is Iran's denial and the false-flag row, so story #1 is the denial, not the strike.
- The Cairo tanker fire was Wednesday 25 November; the Friday item is the driver's detention (#32).
- Senegal's CAS ruling was Tuesday 24 November, so it is not used.
- The Nvidia/Huang reinstatement belongs to an earlier day, so it is not used.
- COP31 opened earlier in November, so it is not the day's story; #34 is instead Marc Marquez's retirement, announced Friday 27 November (Reuters: Ducati said Valencia is his final race).

## How it was checked

- Ran `python3 -P -s main.py` twice with `MAKEFUN_OUTPUT_DIR` set: both runs wrote a **45,520-byte, 1024×1024** PNG with SHA-256 `c16adfd81986e2e5eaaf2dc968a40d00b3d8a5dadfe524b3b819e2376eccc9f8` — **byte-identical**, and identical to the approved render of the previous version.
- The program was rewritten from scratch in its own structure (its own drawing class, scene functions, and data layout) while keeping the same stories, layout, and approved fixes — the identical hash above confirms the picture itself did not change.
- Text-fit was verified by the same wrapping the renderer uses: hero headlines fit in 3 lines, hero summaries in 2, medium headlines in 3, medium summaries in 3, and every digest line fits its 308 px column. Nothing is clipped at full size.

## Files

- `main.py` — the whole program; the only file the grader runs.
- `output/entry.png` — what it draws (regenerated, not committed as the deliverable).
