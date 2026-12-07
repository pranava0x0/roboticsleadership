# Wide news sweep: 2026-12-04 .. 2026-12-07 (run on 2026-12-07)

Method: Google News RSS (3-4d, English and zh-CN) with Google redirect links resolved to publisher URLs (batchexecute), publisher RSS (Robot Report, R&A News, Pandaily, TechNode, IEEE), HN Algolia; primaries read with curl. Items below were checked against titles30.txt and the 12-05 / 12-06 sweeps by company and concept. "High" = primary or company-sourced text read.

## SUMMARY
- 11 verified items (a quieter weekend; most big stories were already tracked). Strongest five: (3) ZeroErr's C++++ round with Harmonic Drive plus domestic back-up suppliers and the founder's note that humanoid orders are mostly test orders; (1) DeepSeek's registry-filed 1.25% stake in a four-month-old robotics software firm; (5) the Hyundai Rotem vs LIG Korean army robot-dog tender opening in January; (8) Weiyi's Hong Kong debut (+90% open, +12.26% close) and the HK IPO weekly; (2) Weifan's RISC-V robot-chip angel round with Leju-linked investors.
- Weak spots: items 5, 7, 9 and 11 rest on aggregators or relays (named in each item); item 6 has no Multiverse primary; items 8 and 11 add facts to tracked stories.
- Policy correction: Lutnick's Senate Banking hearing is Dec 17, not Dec 10 (section a).

## VERIFIED ITEMS

### 1. 2026-12-03 (registry change; reported 2026-12-07) DeepSeek takes 1.25% of Shanghai Wenyu Wali Technology, a four-month-old robotics-and-AI software company; its fourth embodied-AI move
- Summary: Qichacha/Tianyancha data show Hangzhou DeepSeek AI Fundamental Technology Research Co. (DeepSeek's operating entity) subscribed RMB 13,789 (about $2,070) for 1.25% of Shanghai Wenyu Wali (温宇瓦力) Technology, the seventh-largest shareholder; registered capital rose from RMB 1.00M to 1.102M, and Ancient Spark Ltd and Centurium Capital III Ltd also joined. The company was founded Aug 31, 2026 (legal representative Luo Kun); its scope lists AI software, big data and "intelligent robot R&D and sales". It has no public website; no valuation, round size or partnership was disclosed. Gasgoo lists DeepSeek's earlier embodied moves: the Unitree IPO strategic placement in August (Phoenix cites RMB 140.8M, about $20.8M, with a cooperation memorandum), a lead of Winverse AI's multi-million-dollar seed in October (Bloomberg, per Phoenix) and a stake in motion-control firm Ligewanwu (理格万物).
- Primary: https://www.dahecube.com/article/295032.html (Dahe Cube, 2026-12-07, registry-based, read)
- Secondary: https://m.gasgoo.com/news/70480314.html (Gasgoo, 2026-12-07, read); https://tech.ifeng.com/c/8yezQTN7quw (Robot Qianzhan via Phoenix, 2026-12-07; dates the change Dec 3, read)
- Tab: news (lab-into-robotics signal). Complements, does not duplicate, the tracked 12-05 FT hiring item and the Aug Unitree placement. Country: China.
- Confidence: high on the registry facts; low significance of the stake itself (RMB 13.8K). Say "registry filings show", not "DeepSeek invests in a robot maker".

### 2. 2026-12-07 Beijing robot-chip start-up Weifan raises an angel round of "hundreds of millions of yuan", with investors tied to Leju Robotics
- Summary: Weifan (founded May 2025, incubated from Peking University's brain-inspired chip lab) raised an angel round from Yanchuang Group, Crystal Stream Capital and investors affiliated with humanoid maker Leju Robotics (STAR Market Daily, relayed by TechNode). It develops BiGPU, a RISC-V architecture combining general-purpose GPU compute with brain-inspired (spiking) compute for robot perception, planning and motion control; backend design is under way, tape-out is expected in 2027, and it is working with Leju on adaptation, onboard inference and compute boards. Domestic robot compute sits under the BIS foundry-compliance story (12-01 edge item) and Leju's stalled Shenzhen IPO (tracked 11-30).
- Primary: https://technode.com/2026/12/07/robotics-chip-startup-weifan-raises-hundreds-of-millions-of-yuan-in-angel-funding/ (read; the original is STAR Market Daily in Chinese, not read)
- Secondary: Dongdian (动点科技) "维泛智能完成数亿元天使轮融资", 2026-12-07 (headline seen, not read)
- Tab: news / companies (new company, chip layer). Country: China.
- Confidence: high on the round and investors (one English relay of a Chinese primary); amount undisclosed.

### 3. 2026-12-06/07 Shenzhen joint-module maker ZeroErr (零差云控) closes a "several hundred million yuan" C++++ round; says it has 2,000+ customers and keeps a Harmonic Drive supply line plus domestic back-ups
- Summary: Round investors: Luxin Venture Capital, Haihui Investment, Guoyuan Innovation and Tangxing Capital (no lead named). Founded 2016, it makes integrated harmonic joint modules and magnetic encoders (eRob). Company data: 2025 revenue up 100% year on year, 2026 revenue expected "hundreds of millions of yuan", 2,000+ customers. Its supply chain pairs the premium eRob line, built on Harmonic Drive (哈默纳科, Japan) strain-wave reducers, with several domestic harmonic suppliers as back-up ("main plus alternate"). Founder Jia Xiqing says most humanoid orders are still test and validation orders and that industrial, medical and power-work robots remain the revenue base. This is a useful counterweight to the tracked Chinese humanoid demand items.
- Primary: https://news.pedaily.cn/202612/572886.shtml (Pedaily, 2026-12-07, company-sourced, read)
- Secondary: https://m.gasgoo.com/news/70480319.html (Gasgoo, 2026-12-07; headline); 36Kr 硬氪首发 2026-12-06 (headline: "three-year revenue CAGR above 100%")
- Tab: supply-chain (actuators/reducers) and news. Country: China (Japan input).
- Confidence: high on round and investors; revenue figures are company claims.

### 4. 2026-12-05/07 Lumos Robotics (鹿明机器人), founded 2024 by Dreame's former embodied-robot head, closes an A+ of several hundred million yuan
- Summary: Investors: Zhongtai Capital, Xizhou International, Keli Sensor, Shengkun Investment and the Xiong'an Future Industry Fund. Founder Yu Chao (Tsinghua) previously led Dreame's embodied-robot work, including Xiaomi CyberDog and Dreame's quadruped. Products: the full-size biped Lumos LUS, the heavy-load wheeled dual-arm Lumos MOS 2 (50 kg dual-arm payload; bin handling, flexible inspection, assembly in factories), a mini biped and a wheel-leg robot. Lumos has a strategic deal with JD.com targeting over RMB 1B (about $150M) in cumulative sales of its products on JD in three years. A Sohu/Quanqiu Dingzhi relay headlined "RMB 1B raised in 18 months, valuation RMB 5B" is a low-authority compiler; the figures are not in the company text read. Investment-record sites list a Pre-B of several hundred million yuan from the same Zhongtai/Xizhou group, so the A+ may be the same financing relabelled; do not publish a total.
- Primary: https://www.gasgoo.com/robot/news/70480299-seeds-%E5%89%8D%E8%BF%BD%E8%A7%85%E5%85%B7%E8%BA%AB%E8%B4%9F%E8%B4%A3%E4%BA%BA%E5%88%9B%E4%B8%9A-%E5%AE%8C%E6%88%90%E6%95%B0%E4%BA%BF%E5%85%83a/ (Gasgoo Seeds, company-supplied, read)
- Secondary: https://www.dahecube.com/live/904703.html (headline); 36Kr newsflash 2026-12-05 (headline)
- Tab: news / companies. Country: China.
- Confidence: high on investors and products; amount undisclosed; valuation/total unverified.

### 5. 2026-12-06 Hyundai Rotem and LIG Defense & Aerospace will compete in South Korea's army quadruped-robot tender, due to open next month
- Summary: KED Global (Korea Economic Daily English, 2026-12-06): the two are set to meet "next month" in the military tender for "robot dogs"; Hanwha Aerospace sits out the first round. Hyundai Rotem fields the RB-01K it co-developed with Samsung affiliate Rainbow Robotics (KED, July 21, said RB-01K deploys to the Army by end-2026). Quantities and price come only from a Chinese aggregator (IT Times, not KED): an initial 60 to 70 units worth about KRW 50B, with more than 400 added later, under KRW 100M each (about half a Spot), all key actuators from Korean suppliers. LIG Nex1 agreed to buy 60% of Ghost Robotics for $240M (KED link on the page; not read for date). Hanwha's KRW 70B Raion Robotics deal collapse is already tracked 11-20.
- Primary: https://www.kedglobal.com/aerospace-defense/newsView/ked202612060004 (KED Global, read; page text confirms the tender and the Hanwha absence)
- Secondary: https://www.itsdw.cn/news/58575.html (IT Times, 2026-12-07; source of the unit counts and prices, not verified against KED)
- Tab: news (defense robotics / national procurement). Country: South Korea.
- Confidence: medium-high on the tender; low on units and prices (single aggregator relay).

### 6. 2026-12-04 Multiverse Computing releases "Ash", two compressed versions of Physical Intelligence's pi0.5 that run on an 8 GB Jetson
- Summary: Ash-Droid (1.51B parameters) and Ash-Libero (1.46B) are 58.3% and 59.7% smaller than the 3.62B pi0.5 checkpoint; weights are 3.02 GB and 2.92 GB versus 7.47 GB. On an 8 GB Jetson Orin Nano Super, Multiverse measures about 230 ms and 221 ms per decision, about 2.9 GB peak memory and about 21 W, while the original ran out of memory in the same unquantized setup. On a Raspberry Pi 5, Ash-Droid needs 7.1 s per decision (original 16.9 s), too slow for closed-loop control. Multiverse's own MolmoSpaces test gives 30.8% mean success for Ash-Droid versus 20.5% for its origin (source text truncated; company evaluation, not a leaderboard).
- Primary: Multiverse announcement not located; full measurements read at https://www.unite.ai/multiverse-computing-releases-compact-ash-models-for-8-gb-edge-boards/ (Unite.AI, 2026-12-04)
- Secondary: https://www.briefia.fr/en/article/multiverse-computing-unveils-ash-announced-to-be-60-smaller (not read); The Next Web 2026-12-04 (headline)
- Tab: news (capability; open US model reused by a European firm). Country: Spain/Europe building on a US model.
- Confidence: medium (company benchmarks via one trade site).

### 7. 2026-12-07 Tangshan's Hi-Tech Zone plans to buy 268 sets of embodied-robot R&D equipment for a RMB 95.8M public platform
- Summary: A Hebei government procurement intent notice (published on the Hebei procurement site, relayed by IT Times) lists a "humanoid robot intelligent platform" project with a total budget of RMB 95.8M (about $14M), purchasing planned for December: 268 devices for perception/data collection, simulation, testing and model training, in an existing 5,210 sq m trial site, open to regional robot firms and institutes. It is explicitly not a purchase of finished humanoids; target scenes are local steel, equipment manufacturing and emergency inspection.
- Primary: Hebei Government Procurement notice (not located; IT Times says it is on the Hebei procurement website)
- Secondary: https://www.itsdw.cn/news/58721.html (IT Times, 2026-12-07, read; aggregator)
- Tab: china (local-government platform spending; fits provincial-plan theme). Country: China.
- Confidence: medium (single aggregator relaying a procurement notice; locate the notice before citing).

### 8. 2026-12-04 Weiyi Intelligent Manufacturing (微亿智造, 3275.HK) first-day trading: opens +90%, closes +12.26%; the HK IPO weekly also confirms Youibot's hearing pass (NEW FACTS on tracked 12-04 listing item)
- Summary: Public tranche was about 2,543x subscribed; it opened at HK$22.98 (+90.38% on the offer price), fell as much as 44.5% from the intraday high, and closed at HK$13.55 (+12.26%) with a market cap of HK$5.05B and turnover of about HK$346M (Sina Finance's HK IPO weekly, Dec 6). Same weekly: 127 Hong Kong IPOs in 2026 raising about HK$410.7B; Youibot (a mobile-manipulation robot maker; 2025 revenue RMB 340M, net loss RMB 384M, 1H26 revenue RMB 168M, +32.3%) passed its hearing; no new filings that week. The tracked item covers the cut raise (HK$450M versus HK$800M planned); these first-day numbers are new.
- Primary: https://cj.sina.cn/articles/view/7922921000/1d83e2e2801901mdqe (Sina Finance, 2026-12-06, read)
- Secondary: https://www.thepaper.cn/newsDetail_forward_34624082 (The Paper, 2026-12-04, headline)
- Tab: news (Hong Kong IPO window; sentiment). Country: China.
- Confidence: high (read).

### 9. 2026-12-06 Stord records warehouse workers' movements to train robots (Forbes)
- Summary: Logistics firm Stord says employees at its Atlanta warehouse (about 400 workers; headcount participating undisclosed) wear sensors that record video and motion, already feeding simulation and robot training, and CEO Sean Henry wants to sell the data to AI developers. It opened a 10,000 sq ft physical-intelligence lab at Atlanta HQ in May; it runs 40 warehouses and leases space in 60 others and says it delivered to almost 20% of US homes in 2025 for about 1,000 customers. Forbes' demonstration used a technician in motion-sensing gloves, not a robot working alone, and no outside data sale is reported. Compare with the tracked PaXini, Hugging Face and BAAI data items (data collection at scale is a theme).
- Primary: Forbes (2026-12-06, not read; Forbes Middle East reprint https://www.forbesmiddleeast.com/innovation/under-30/inside-this-logistics-unicorns-plan-to-transform-into-an-ai-powerhouse not read)
- Secondary: https://superpowerdaily.com/posts/stord-is-collecting-warehouse-workers-movements-to-train-robots (Superpower Daily, an AI-assisted digest; read)
- Tab: news (US data-collection approach). Country: US.
- Confidence: medium-low (digest of Forbes; read Forbes before use).

### 10. 2026-12-07 Chengdu Humanoid Robot Innovation Center unveils Hongxu-2 (鸿鹄贰号), billed as the tallest full-size biped humanoid
- Summary: Specs from the centre: 2.05 m tall, 100 kg, 74 joint degrees of freedom, payload above 50 kg (claimed highest in China among full-size humanoids), 360-degree joint and torso rotation, tactile skin with 100,000 sensing units per cm2 at 1,500 Hz; aimed at industrial and engineering heavy handling. The centre says it already works with China Power Construction and Shudao Group on engineering use. All figures are manufacturer claims; no price, order or unit count.
- Primary: https://tech.ifeng.com/c/8yemqg3GbPl (IT Home relay on Phoenix Tech, 2026-12-07, read)
- Secondary: https://news.mydrivers.com/1/1171/1171360.htm (headline)
- Tab: news / china (state-linked innovation centre; low priority, spec claims only). Country: China.
- Confidence: medium (claims only).

### 11. 2026-12-06 Suzhou Lexiang (乐享科技) says it delivered more than 2,000 units by end of November and expects 3,000 a month by year-end (NEW FACTS on tracked 12-03 Pre-A+ item)
- Summary: A Chaoqi Wang feature (low-authority) repeats the company's disclosure: batch production from October, 2,000+ units delivered by Nov 30 (mostly B2B: kindergartens, elder care, show homes), monthly capacity above 3,000 within the year. Round history: about RMB 500M Pre-A in July led by Ant Group (with Geely Capital, 37 Interactive, Hejing Puhua, Monolith), and a Pre-A+ in September led by Suzhou funds (Suzhou Venture Capital, Yufu, Wuzhong) ahead of the announcement tracked 12-03; cumulative funding above RMB 1B in five rounds. The article itself notes no price, margin or repeat-order data. Product: 88 cm "Bridge" for roughly RMB 10K, said to have sold 1,000 units in a week.
- Primary: company disclosure not located; relay https://www.ichaoqi.com/zhuanlan/2026/1206/91531.html (read)
- Tab: news (delivery figure for a small humanoid). Country: China.
- Confidence: low-medium (company figures via a feature; no independent count).

---

## (a) DATED POLICY HOOKS AND REFRAMINGS
- 2026-12-09 House Foreign Affairs South and Central Asia subcommittee hearing "The Rise of Robotics" (tracked); also the MIIT nine-standard comment window closes Dec 9 (tracked 12-02).
- CORRECTION to the brief: Commerce Secretary Lutnick's Senate Banking hearing is Dec 17, not Dec 10. Axios (2026-12-03): the committee authorized Chairman Scott to subpoena if he skipped; he then agreed to testify publicly Dec 17 (the earlier Dec 10 slot was dropped). The topic is Nvidia chip exports to China, not robots; it matters as the export-control authority fight (Sen. Kennedy: Congress could strip Lutnick of export-control authority, per BigGo, unverified). BigGo's claim of a Dec 10 Huang House Intelligence session could not be confirmed (NBC places his closed-door session with HFAC and China Select Committee leaders). Source: https://axios.com/2026/12/03/lutnick-subpoena-nvidia-jensen-huang (search result, not opened).
- 2027-01-05 USTR Section 301 comments due; 2027-01-25 hearing (tracked); 2027-01-07 Autonomous Warfare Command nominee (tracked); 2027-01-05 FDA discussion-paper comments (tracked); 2027-02-22 NIOSH humanoid comments (tracked); 2026-12-29 China legged-robot export licences begin (tracked).
- Korea: army quadruped tender opens in January 2027 (item 5); a procurement-driven theme (Rainbow/Hyundai Rotem vs LIG, Hanwha out) joins the tracked Korean national-platform contest (2027).
- Framing: item 3 (ZeroErr says humanoid orders are mostly test/validation) and item 8 (Weiyi's volatile debut) sit beside the tracked Caixin funding-freeze item; they are descriptive data points on demand and capital conditions, not forecasts.

## (b) REJECTED DUPLICATES AND STALE ITEMS
- ABB supplies 1,700+ robots to BMW Neue Klasse body shops (Wisevoter 12-04, Unite.AI) = ABB announcement of 2026-11-11 (R&A News). Re-dated relay.
- Amazon Nevada robotics center "opened to press Dec 3" with about 5,000 robots (Wisevoter 12-05, an AI-written relay): FOX5 toured the same VGT1 on 2026-08-26; no December event confirmed. Stale.
- Asylon/Agility Digit at Robins AFB (WSB-TV 12-06, AJC 12-03, Defense Post 12-04) = tracked 12-03 (only added the Warner Robins Air Logistics Complex name and the MARIA system).
- China's draft "emotional dependence" robot rules (CTV, TechTimes, Law Commentary, Digg, 12-04 to 12-06) = tracked 12-02 MIIT nine mandatory standards (ethics-design standard). Not re-offered.
- Tesla Optimus (shareholder meeting, London showcase, 80% of revenue, Q4 2027 mass production, Fremont line), AgiBot valuation above RMB 60B, XPeng IRON pricing, Amazon FAR-1, DeepSeek/Moonshot/MiniMax hiring (36Kr 12-06/07), Mitsubishi Estate/AgiBot, Cenotian, Sunrise Robotics, TerraFirma, Applied Impact, Dyna Robotics talks, Promise Robotics Series B (Evertiq/Wisevoter 12-07 relabel of the tracked 11-17 C$40M round), Agile Robots $500M, Samsung/LG CES humanoids, Seoul-Shenzhen visit, Machina Huntsville plant, Hyundai Ulsan plant, Enchanted Tools liquidation, D-Robotics Sunrise 7 plan, Counterpoint shipments, PitchBook: all tracked or in the 12-05 and 12-06 sweeps.
- Off-thesis: Kaiwuji (开物纪) near-$100M Pre-A (AI materials), Coram AI $66M (video security), Cognition $3B, Isomorphic $5B, Starcloud $250M, Method Security.
- Too thin or unverifiable: Zeroth "$15M seed" (Dealroom 12-05; appears to be the Lexiang/Zeroth Ant-led round, tracked), Contoro Korea expansion (Tech in Asia 403, a US start-up's office), Digua/D-Robotics chip shipments of 10M units (tracked as the Sunrise 7 item), FF Robotics 429 units sold in November (Faraday Future, delisting notice; low authority), Titan/Tai Hu (钛虎) Core-1 joint modules "60% cheaper" (headline only; Gasgoo, not read), Chuan Robot RMB 110M placement for a humanoid base (headline only), Geek+ Gino 1 and Horizon HoloMotion-2 (Pandaily pages did not render), Odyssey world model (interview, no figures), Georgia/Robins items.

## (c) ACCESS NOTES
- Federal Register API query for robot/humanoid/robotics notices published since 12-03 returned only the tracked USTR Section 301 notice.
- HN Algolia queries returned non-JSON (rate limit or encoding) and were skipped; Bing News RSS returned nothing; TechNode, Pandaily, Robot Report, R&A News and IEEE RSS worked (IEEE has nothing new since Dec 4 Video Friday). Pandaily article pages render empty without JS; TechInAsia 403.
- Google News redirect resolver worked for about 25 lookups without throttling when spaced 1.2s apart.
- Currency: RMB 95.8M approx $14M and RMB 1B approx $150M at about 6.67 CNY/USD; KRW 70B = $52.3M per KED.
- Nothing in the repo was edited. Scratch: /private/tmp/claude-501/s/350864387231/scratchpad/s7/.
