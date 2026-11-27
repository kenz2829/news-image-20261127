# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kenz2829/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kenz2829/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A pure-Python program that draws one 1024×1024 picture summing up the world's news on **Friday 27 November 2026**: 35 real stories from all 7 regions, 6 key metrics, a world map with numbered pins, and a digest. Built for the make.fun open bounty `news-image-20261127` ($100 USDC prize pool).

## Run it

```sh
python3 -P -s main.py
```

Writes `output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` when set). Pure standard library only — no Pillow, no network, deterministic output.

---

## The 35 stories — Friday 27 November 2026

Every story happened or was first reported on Friday 27 November 2026. Contested claims carry explicit attribution in the image and below.

| # | Story | Source |
|---|-------|--------|
| 1 | Iran denies Kuwait drone deaths — Tehran denies role as Italy mourns two technicians killed in Kuwait. (The strike itself was Thursday; the Nov 27 news is the denial and the false-flag row.) | Reuters |
| 2 | EU summit ends early, loan stalls — Leaders fail to agree budget; 24 states back 45bn euro Ukraine loan. | Reuters |
| 3 | China vows support, chips soar — Beijing pledges market backing; chip shares surge as stocks rally. | Reuters |
| 4 | ECB picks de Cos as next chief — Eurozone governments choose Spaniard to succeed Lagarde at ECB. | Reuters |
| 5 | Thanksgiving storms cut power — Storms flood US states, cut power and postpone Macy's 100th parade. | AP |
| 6 | Ebola passes 12,000 cases — Congo outbreak hits 12,021 cases and 5,904 deaths; fighting disrupts aid. | AP |
| 7 | NZ coalition one seat short — Final count leaves ruling bloc on 65 of 130 seats; Opportunity Party decides. | AP |
| 8 | Hamas weighs Gaza response — Group consults factions as Katz threatens to displace one million Gazans. | AP |
| 9 | US partners reject tariff plan — China, Japan and others reject US case for tariffs on 14 economies. | AP |
| 10 | Bangladesh factories shut over pay — 400 plants shut as workers reject 17,000 taka monthly minimum wage. | multimedianews |
| 11 | UN sees zero sea-trade growth — UNCTAD projects no growth in maritime trade in 2026; it carries 80% of goods. | UNCTAD |
| 12 | Houthi drone hits Saudi refinery — One Nepali worker killed at Jazan; output halted. | Reuters |
| 13 | Saudi hits 50 Houthi targets — Riyadh says jets hit sites in Sanaa and Saada. | multimedianews |
| 14 | Russia fires 155 drones at Ukraine — One killed in Zaporizhzhia; NATO jets scramble. | Kyiv Post |
| 15 | Zelenskyy warns of mass strike — Kyiv says Russia readies strike on energy sites. | Reuters |
| 16 | Trump urges Putin to end war — Trump says he pressed Putin to stop aggression. | thebilig |
| 17 | North Korea halts aid to Russia — Pyongyang reportedly suspends military aid. | 10things.news |
| 18 | Britain calls 100,000 veterans — UK contacts veterans over military readiness. | 10things.news |
| 19 | Serbia sets Dec 27 election — Vote set after Vucic resigned in September. | multimedianews |
| 20 | UK court convicts train stabber — Williams guilty of attempted murder of 14. | multimedianews |
| 21 | Turkey ratifies Mecca defence pact — Attack on one member counts as attack on all. | Reuters |
| 22 | Saudi strike kills 11 in Taiz — Houthis say homes hit; most dead are children. | IANS |
| 23 | Kurds protest Baghdad takeover — Thousands rally in Irbil over oil and borders. | AP |
| 24 | Pakistan convoy blast kills 4 — Bomb hits army convoy in Balochistan; 7 hurt. | IANS |
| 25 | Karachi collapse toll hits 7 — More bodies found; 14 still missing in rubble. | YouTube roundup |
| 26 | Bangkok oil blast hurts 7 — Blast and fire at depot force residents to flee. | AP |
| 27 | China warns on US tariffs — Beijing reserves right to act over tariff plans. | Guardian |
| 28 | India-US trade deal nears done — Goyal says agreement is close to completion. | World Pulse 360 |
| 29 | Nvidia halts SE Asia shipments — Firm stops server shipments, FT reports. | FT |
| 30 | Hungary opens secret police files — Budapest opens files; finger-pointing begins. | TFI |
| 31 | Niger gunmen kill 30 — Gunmen kill 30 and burn homes in Niger State. | multimedianews |
| 32 | Cairo tanker driver detained — Prosecutors hold driver after fire killed 31. (The fire was Wed 25 Nov; the Nov 27 item is the detention.) | YouTube roundup |
| 33 | UK net migration falls to 77,000 — Net migration drops to 77,000, figures show. | thebilig |
| 34 | COP31 opens in Antalya — Climate talks open in Turkiye on Friday. | ACTA |
| 35 | Black Friday shoppers hunt deals — US shoppers hunt bargains as budgets bite. | World Pulse 360 |

**Key metrics (KPI bar):** Brent $97.71 • Gold $3,565 • Nikkei +2.1% • Ebola 12,021 cases • NZ 1 seat short • Kuwait 2 killed.

## Date-check notes

- The Nvidia/Huang reinstatement is NOT used: it belongs to an earlier day (the Nov 24 judge flagged it as such).
- Senegal's CAS ruling was Tue 24 Nov, so it is NOT used here.
- The Cairo tanker fire was Wed 25 Nov; the Nov 27 item is the driver's detention.
- The Kuwait drone attack was Thursday; the Nov 27 item is Iran's denial and the false-flag row.

## Verification performed

- Ran `python3 -P -s main.py` twice: both wrote `output/entry.png`, **45,564 bytes, 1024×1024, SHA-256 `d2754cec96eadb2ed831f245c8fadd62af47be50ffb587fc47857b5a9c95fe40` — byte-identical**.
- Text-fit check (same wrap function as the renderer): hero headlines ≤3 lines, hero summaries ≤2 lines, medium headlines ≤3 lines, medium summaries ≤3 lines, digest headlines/details fit their 308 px columns, title fits in 992 px, KPI fits. No clipping found on visual inspection at full size.
- Layout: same broadsheet as the Nov 24 entry: huge title, 3 hero cards, 8 medium cards, large map with 11 pins, 2-column digest, verification footer.
- Honest limit: the renderer is pure-stdlib with a hand-built 5×7 bitmap font, so there is no true anti-aliasing; the type is chunky pixel by design.

## Layout

Ivory `#FAF7F0` / navy `#101E33` / gold `#C69E36` broadsheet. Original flat-vector drawings (no photos, no copied artwork). `main.py` is the only program; `entry.png` is its output.
