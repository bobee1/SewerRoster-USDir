# SewerRoster keyword research (Semrush, 2026-12-23)

Research only. Nothing on the site was changed. Raw exports are in
[`docs/research/semrush-2026-12-23/`](research/semrush-2026-12-23/).

- **Source:** Semrush API through the Semrush connector, US database, latest month. Volumes are US monthly averages over 12 months; KD is Semrush's Keyword Difficulty (0 to 100); CPC is the advertiser cost per click in USD.
- **Account:** the trial account (linkbuilder.ltd@gmail.com). The connector reported 26,160 units after a 10-unit test call, matching the 26,170 the website showed at 10:28 UTC, so it draws on the same account.
- **Units:** 26,170 at the start. First round 13,460 spent (cities 1,640; guides 8,800; rival directories 3,000; two single-keyword checks 20). Second round (sections 4 and 5) about 5,980 spent: the page-one checks were billed at 50 units a row, not 10, and the charge showed up late. Third round (section 6) 4,080 spent. 23,520 spent in all, 2,650 left.
- **City phrasings:** the same two as the earlier "Sewer line repair city check" page ("sewer line repair [city]" and "sewer repair [city]"), plus "sewer line replacement [city]". "Near me" searches can't be split by city and are not included.

## 1. Cities: 50 more metros

Full list: [`city_volumes_50_metros.csv`](research/semrush-2026-12-23/city_volumes_50_metros.csv). The first-two-phrasings column compares directly with the 20 cities already checked (Indianapolis 890, Denver 800, Phoenix 780, Las Vegas 780, Chicago 710, Atlanta 680, Dallas 530 ... Tulsa 100).

| # | City | First two phrasings | All three | Top CPC | KD |
| --- | --- | --- | --- | --- | --- |
| 1 | Madison, WI* | 1,000 | 1,050 | $21.38 | 11 |
| 2 | San Diego, CA | 990 | 1,040 | $22.67 | 5 to 12 |
| 3 | Seattle, WA | 710 | 800 | $74.00 | 9 to 37 |
| 4 | Salt Lake City, UT | 690 | 800 | $65.80 | 4 to 6 |
| 5 | Portland, OR | 570 (+170 "portland oregon") | 610 | $50.47 | 8 to 15 |
| 6 | Cincinnati, OH | 380 | 520 | $23.91 | 7 to 13 |
| 7 | Colorado Springs, CO | 350 | 490 | $60.45 | 4 to 11 |
| 8 | Minneapolis, MN | 460 | 480 | $25.83 | 10 to 45 |
| 9 | Sacramento, CA | 420 | 460 | $21.18 | 4 to 13 |
| 10 | Dayton, OH | 190 | 450 | $22.58 | 2 |
| 11 | Pittsburgh, PA | 400 | 440 | $23.17 | 2 to 14 |
| 12 | Milwaukee, WI | 350 | 400 | none shown | 3 to 6 |
| 13 | Fort Worth, TX | 340 | 380 | none shown | 4 to 6 |
| 14 | San Jose, CA | 300 | 370 | $12.97 | 5 to 7 |
| 15 | Omaha, NE | 310 | 350 | none shown | 10 |
| 16 | Albuquerque, NM | 240 | 310 | $30.20 | 5 to 14 |
| 17 | Tucson, AZ | 280 | 310 | $14.86 | 6 to 8 |
| 18 | Louisville, KY | 280 | 310 | none shown | 9 to 10 |
| 19 | Mesa, AZ | 240 | 310 | $20.40 | 1 to 2 |
| 20 | St. Louis, MO | 240 | 290 | $16.20 | 8 to 45 |

*Madison is doubtful: "sewer line repair madison" shows 1,000 but "sewer line repair madison wi" shows 0, and other Madisons (AL, MS, NJ, CT) share the phrase. Treat it as unconfirmed until a Google check.

What the 50 show:
- **Five new cities beat Dallas (530):** San Diego, Seattle, Salt Lake City, Portland and (if real) Madison. Seattle, Salt Lake City, Colorado Springs and Portland also have the highest ad costs in the whole set ($50 to $74 a click), so calls there are likely worth the most.
- **Big East Coast cities are low** on these exact phrasings: New York 50 (but Brooklyn 110, Long Island 180, NYC 80, Queens 50, Staten Island 20), Boston 50, Washington DC 40, Philadelphia 230. People there search by borough, suburb or "near me", so city pages there would need neighborhood pages to pay off.
- **No data at all:** Fresno, Bakersfield (70 for "bakersfield ca"), Hartford, El Paso (20 for "el paso tx").
- **Extra cities pulled as variants:** San Francisco 200 (two phrasings), Oakland 90.
- Every difficulty score is low (most under 15), same as the first 20 cities.

## 2. Guides: keyword ideas

Raw files: `guide_*.csv` and `head_terms.csv`. Picks below leave out unrelated rows (water pipes that burst, sewing patterns, buying a camera tool).

| Guide | Lead keyword (volume, KD) | Other keywords worth covering |
| --- | --- | --- |
| Sewer line replacement and repair cost | sewer line replacement cost (3,600, 23); sewer line repair cost (1,300, 19) | trenchless sewer line replacement cost 880; cost to replace sewer line 720; main sewer line clog repair cost 590; cost to replace 50 feet of sewer line 480 (KD 8); trenchless sewer line repair cost 480; collapsed sewer line repair cost 320; sewer line replacement cost calculator 210 (KD 4); cost per foot 140; under slab 140 |
| Trenchless sewer repair | trenchless sewer repair (18,100, 31) | trenchless sewer line replacement 12,100; trenchless sewer line repair 8,100; trenchless sewer repair pros and cons 480; what is trenchless sewer repair 390; how does trenchless sewer repair work 320; no dig sewer line repair 880 |
| Sewer pipe lining | sewer pipe lining (2,400, 8) | sewer pipe lining cost 720; sewer pipe lining vs replacement 260 (KD 8); epoxy sewer pipe lining 210; cost per foot 210 (KD 3); lining clay sewer pipe 110; cast iron sewer pipe lining 90 |
| Pipe bursting | pipe bursting (2,900, 24) | trenchless pipe bursting 2,400 (KD 10); pipe bursting sewer line replacement cost 140 |
| Sewer camera inspection and sewer scope | sewer camera inspection (14,800, 48); sewer scope (5,400, 30) | sewer line camera inspection 5,400 (KD 21); sewer scope inspection 2,900; sewer scope inspection cost 1,000 (KD 14); sewer line camera inspection cost 720; sewer camera inspection cost 590; what is a sewer scope 170 (KD 6); home inspection sewer scope 140 |
| Sewer lateral and who is responsible | sewer lateral (1,300, 5); sewer lateral inspection (1,300, 16) | sewer lateral replacement 880; what is a sewer lateral 390; sewer lateral replacement cost 260; who is responsible for main sewer line 210 (KD 7); when is the city responsible for sewer lines 210; who is responsible for sewer line under street 210 (KD 3); does the city fix sewer lines 210 (KD 5); who is responsible for sewer line repair 140 (KD 4) |
| Insurance and protection plans | does homeowners insurance cover sewer line replacement (390, 33) | is sewer line insurance worth it 260 (KD 7); is water and sewer line protection program worth it 210; does home insurance cover sewer line replacement 210; does homeowners insurance cover sewer lines 170 |
| Sewer line basics (FAQ) | how deep are sewer lines buried (390, 2); how often should sewer lines be cleaned (390, 2) | what dissolves tree roots in sewer lines 390; how long do sewer lines last 170 (KD 1); how long does it take to replace a sewer line 170 (KD 6); what is belly in sewer line 170; sewer line belly repair cost 110; can a sewer line freeze 210; how to find sewer line 210 |
| Sewer backup (emergency) | sewer backup repair cost (2,400, 0); cost to fix sewer backup (2,400, 14) | emergency sewer repair 2,400 (KD 11); plumber for sewage backup 2,900 (KD 8) |

Head terms for the home page and service pages: sewer line repair 90,500 (KD 44); sewer line repair near me 49,500 (KD 16); replace sewer line 33,100 (KD 24); sewer repair 12,100 (KD 11); sewer line replacement 9,900 (KD 18).

Easiest openings (decent volume, KD under 10): sewer pipe lining, sewer lateral, sewer backup repair cost, how deep are sewer lines buried, how often should sewer lines be cleaned, cost to replace 50 feet of sewer line, trenchless pipe bursting, sewer pipe lining vs replacement.

## 3. Rival directories

Each pull is the domain's 50 sewer keywords that bring it the most traffic (`comp_*.csv`).

- **Angi** is the main rival. Its cost article ranks #3 for "sewer line repair" (90,500) and #2 to #4 for replace sewer line, sewer line replacement, repair sewer line and sewer line repair cost. Its trenchless cost article is #3 for "trenchless sewer line replacement" (12,100), and its camera inspection cost article is #5 for "sewer camera inspection" (14,800). It also has city versions of the cost article (Seattle, Columbus) and city company lists (Pueblo, Sheboygan) that rank for small-city searches. Its "near me" page is #5 for "sewer line repair near me".
- **Yelp** wins "near me" searches with city search pages (#1 for "sewer line repair near me" with a Sacramento page; #1 for "sewer repair near me" with a Chicago page) and business pages. It has no guides.
- **HomeAdvisor** is weak on sewer now. Its best are a "near me" camera inspection page (#4, 14,800), a Miami city page (#4 for "miami sewer line replacement specialists", 2,400) and its sewer main cost page (#2 for "sewer lateral replacement cost").
- **Thumbtack** has thin city service pages that sit at #5 to #8 for city searches we care about: "sewer line repair houston" #6, "sewer repair las vegas" #8, "sewer line repair san diego" #7, "sewer line repair charlotte nc" #5.
- **HomeGuide** has city pages at the top of a few city searches ("san diego sewer line repair" #1, "sewer line repair in chandler az" #2, "sewer line repair mesa" #6, "sewer repair las vegas" #9) and cost pages for sewer cleanout and installation.
- **Fixr** has no sewer keyword in the top 20; its cost pages sit at #20 to #50.

What it means: on city searches the rivals are thin Thumbtack and HomeGuide city pages and Yelp search pages, so a city page with checked listings has a real chance, including Las Vegas where both sit at #8 and #9. For guides, Angi holds the cost and trenchless topics; lateral ownership, insurance and the basics questions show no directory in these pulls.

## 4. Page one for the top 10 new cities

Raw file: [`serp_top10_new_cities.csv`](research/semrush-2026-12-23/serp_top10_new_cities.csv). Semrush's national US results for "sewer line repair [city]" ("sewer repair seattle" for Seattle), top 10 organic, not set to each city's location, so local results may differ.

| City | Directories on page one | Other things on page one |
| --- | --- | --- |
| Madison, WI | Yelp #2, Angi #5 | Reddit #1 and #8 (r/madisonwi), Roto-Rooter #3, a Madison, OH plumber #4 |
| San Diego, CA | Yelp #2, Thumbtack #7 | Local sewer firms; a zoo page at #10 |
| Seattle, WA | Yelp #2, Angi #9 | City of Seattle repair methods page #1, Reddit #5, Facebook #7 |
| Salt Lake City, UT | Yelp #4 and #10 (question pages) | Local plumbers, Reddit #5, Facebook #7 |
| Portland, OR | Yelp #3, Angi #10 (cost article) | City of Portland pages #2 and #8, Reddit #5 |
| Minneapolis, MN | Angi #3 and #4, Yelp #9 (question page) | City of Minneapolis #2, Facebook #6 |
| Sacramento, CA | Yelp #4 | Reddit #3, Roto-Rooter #6, the sewer district #7, Facebook #9 |
| Pittsburgh, PA | none | Two lead-generation sites #1 and #2, a TV news video, YouTube, Instagram, Facebook, Reddit; a transit page at #10 |
| Cincinnati, OH | Yelp #6 | Reddit #1, Roto-Rooter #9, Facebook #8, Instagram #10 |
| Colorado Springs, CO | Yelp #1 | Local plumbers, Facebook #9; Disney Springs at #10 |

What it shows:
- **Weak page ones:** Pittsburgh has no directory and is full of video, social and lead-generation pages. Cincinnati, Sacramento and Salt Lake City have only one directory, and Reddit or Facebook posts sit in the top 10 in 8 of the 10 cities. A checked city page has room in all of them.
- **Madison is Madison, WI** on page one (r/madisonwi, Yelp Madison WI, Angi WI), but every other Madison phrasing shows 0 searches (section 5), so the 1,000 is still doubtful.
- **City government pages rank** in Seattle, Portland and Minneapolis, so city pages there should link to and build on the city's own sewer rules, as the launch cities do.

## 5. More phrasings for 30 cities

Raw files: [`extra_phrasings_30_cities.csv`](research/semrush-2026-12-23/extra_phrasings_30_cities.csv) and [`city_totals_30_cities.csv`](research/semrush-2026-12-23/city_totals_30_cities.csv). Four more phrasings for the 20 cities on the city check page plus the top 10 new ones: "sewer line repair in [city]", "[city] sewer line repair", "sewer line repair [city] [state]" and "trenchless sewer repair [city]".

| City | First two phrasings | Four more | All six |
| --- | --- | --- | --- |
| Phoenix | 780 | 1,170 | 1,950 |
| Denver | 800 | 700 | 1,500 |
| Indianapolis | 890 | 390 | 1,280 |
| Houston | 500 | 770 | 1,270 |
| San Diego | 990 | 270 | 1,260 |
| Dallas | 530 | 670 | 1,200 |
| Seattle | 710 | 360 | 1,070 |
| Chicago | 710 | 340 | 1,050 |
| Las Vegas | 780 | 250 | 1,030 |
| Atlanta | 680 | 330 | 1,010 |
| Madison | 1,000 | 0 | 1,000 |
| Salt Lake City | 690 | 300 | 990 |
| Portland | 570 | 330 | 900 |
| San Antonio | 400 | 380 | 780 |
| Cincinnati | 380 | 380 | 760 |
| Sacramento | 420 | 310 | 730 |
| Los Angeles | 470 | 230 | 700 |
| Charlotte | 370 | 320 | 690 |
| Austin | 370 | 290 | 660 |
| Minneapolis | 460 | 190 | 650 |
| Colorado Springs | 350 | 270 | 620 |
| Kansas City | 470 | 140 | 610 |
| Pittsburgh | 400 | 210 | 610 |
| Columbus | 300 | 270 | 570 |
| Orlando | 260 | 130 | 390 |
| Nashville | 220 | 130 | 350 |
| Tampa | 220 | 120 | 340 |
| Sarasota | 210 | 130 | 340 |
| Jacksonville | 190 | 80 | 270 |
| Tulsa | 100 | 100 | 200 |

What it shows:
- **Houston and Dallas move up** once all six phrasings count: Houston is 4th (1,270) and Dallas 6th (1,200), ahead of Seattle, Chicago and Las Vegas.
- **Next cities by total, after the five built and Atlanta (in progress):** Houston, San Diego, Dallas and Seattle, then Salt Lake City and Portland.
- **"Trenchless sewer repair [city]" is worth a section on each city page:** 320 a month in Phoenix and Chicago, 260 in San Antonio, 170 in Denver, Seattle, Austin and Cincinnati.

## 6. Keyword workbook (500 keywords re-checked)

[`SewerRoster_keywords_2026-12-23.xlsx`](SewerRoster_keywords_2026-12-23.xlsx) holds everything from this research so it can be used after the Semrush trial ends: the 500 chosen keywords (300 city phrasings, 200 guide and service terms) with volume, CPC, competition, difficulty, intent, result count and a 12-month trend, plus the city totals, the 50-city list, the guide ideas, the rival directories' keywords and the page-one results. 400 of the 500 were re-checked in a final pull with trends; 100 smaller-city phrasings reuse the same-day first pull to save units. Raw files: `validated_500_batch*.csv`.

What the re-check adds:
- **Madison is not real demand:** "sewer line repair madison" (1,000) comes from one spike month; every other month is near zero.
- **Volumes held steady** for the cities and guide terms between the two pulls on the same day.

Position Tracking: a Semrush project "SewerRoster" (sewerroster.com, United States, desktop) was created. Adding keywords through the connector charges API units per keyword, which the trial balance could not cover: the first 100 city keywords went in but showed "Gathering keywords data: 0/100" and the rest were not added. Its data would only live in Semrush until the trial ends.

Site Audit: not run. Semrush's crawler is meant for sites the owner runs, and SewerRoster is not live yet, so the 100,000 crawl pages were not used on rival sites.

## Not checked

- Google results with the location set to each new city, ads and the map pack (section 4 uses Semrush's national results).
- Whether lead buyers take sewer calls in the new cities.
- Rival keywords beyond each domain's top 50 sewer keywords by traffic.
