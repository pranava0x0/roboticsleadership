# Research sweep 2026-12-19 (window 2026-12-16 .. 2026-12-19)
Started: 2026-12-19. Findings appended as they land. Confidence: High = primary read, Medium = reputable press only, Low = single social post.


## LEAD RESULTS

### Lead 1 — CONFIRMED: Amazon signs Zipline for drone delivery from 2027
- Headline: Amazon signs Zipline to fly drone deliveries for its Amazon Now 30-minute service from 2027, its first outside drone partner
- Date: 2026-12-18 (Amazon post "Published: December 18, 2026"; Axios exclusive and CNBC same day)
- Summary: Amazon says Zipline, an FAA-certified operator, will deliver "predominantly" for Amazon Now (30-minute quick-commerce) from smaller Amazon Now and select Same-Day sites around the country starting in 2027, complementing Prime Air (which serves larger fulfillment sites). Zipline keeps its own FAA Part 135 certification; both firms take part in UAS Traffic Management. No dollar value, volume or city list disclosed ("will share where ... closer to launch"). Prime Air "available today in 14 states" and "delivered hundreds of thousands of packages by drone this year" per Amazon. CNBC says "13 states" (CNBC is the stale one; Amazon's post says 14). CNBC adds: Zipline founded 2014, operates in three states, >2.5M commercial deliveries as of July, closed a $1.5B round at $21.5B valuation "last month" (check whether the Nov 2026 Zipline round is already tracked; not in the 30-day headline list).
- Primary (READ): https://www.aboutamazon.com/news/company-news/amazon-zipline-drone-delivery-agreement
- Second: https://www.cnbc.com/2026/12/18/amazon-signs-deal-with-rival-zipline-to-boost-drone-deliveries.html (read); Axios exclusive via MSN https://www.msn.com/en-us/technology/tech-companies/exclusive-amazon-taps-zipline-for-its-first-drone-delivery-partnership/ar-AA2jRYth (not read); WSJ https://www.wsj.com/tech/amazon-picks-startup-zipline-for-drone-delivery-560f9aa7 (paywalled)
- Region: US. Confidence: High (primary read).
- Tracking note: "Zipline" is a tracked company; the 11-20 FAA 130,000-deliveries/day item is tracked, this deal is not.

### Lead 2 — CONFIRMED but misnamed: NVIDIA GEAR "SuperSONIC" (not a "foundation model"; a 3-layer humanoid system) 
- Headline: NVIDIA's GEAR lab publishes SuperSONIC, a single humanoid system that walks, climbs stairs, opens doors and picks up objects on a Unitree G1; code "coming soon"
- Date: 2026-12-18 (tech report PDF created 2026-12-18 17:37 UTC; The Defiant and Digg coverage 12-18)
- Summary: SuperSONIC = System 0 whole-body controller (trained across 4 task groups, 1.44M motion clips, ~3,328 h, 256 GPUs, 524,288 parallel sims) + System 1 perceptive policy (flow-matching "GR00T 2 Lightning" built on a 2B Cosmos Predict 2.5 transformer, or autoregressive Qwen3.5-9B) + System 2 agentic control (GPT-6 Astra / "Skydive" GUI agent). Real-world Unitree G1 results: tabletop pickup 94/100 (up to two retries allowed per trial, so not a first-try score), floor pickup 78/100, placement 88/100, doors/cabinets/drawers 78% of 105, navigation 178/184 (97%) in two rooms unseen in training with navigation data generated entirely in simulation, stairs 171/176 (97.2%) in the wild; sim GRPO post-training lifted placement 77.7% to 96.1%. The page never uses the words "zero-shot"; the closest facts are sim-only navigation data and unseen rooms. 
- Primary (READ): https://nvlabs.github.io/SuperSONIC/ (NVIDIA GEAR project page; canonical per Digg: https://research.nvidia.com/labs/gear/supersonic/ returned 403 to curl); tech report https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf (83 MB; downloaded, metadata read, text not extracted - no PDF tool)
- Second: https://thedefiant.io/frontier/ai/nvidia-unveils-supersonic-humanoid-ai-code-still-to-come (Cloudflare-blocked to curl, headline only); https://digg.com/ai/e06giuhe (read; aggregator, notes 94% is with retries)
- No NVIDIA developer-blog post exists (developer.nvidia.com/blog search for SuperSONIC: "no results"). Jim Fan's X post not read.
- Region: US (NVIDIA research on Unitree G1, a Chinese-made robot - worth noting for the US-China hardware dependence thread). Confidence: High for the project-page facts (primary read); Low for the "zero-shot" framing (not stated on the page).

### Lead 4 — REJECTED as new: Rhoda AI $450M was announced 2026-03-10 (not tracked as a company; one Oct touch item tracked)
- Headline: Rhoda AI exited stealth with a $450M Series A at a $1.7B valuation
- Date: 2026-03-10 (Business Wire / Reuters / Bloomberg). Not new for the 12-16..12-19 window.
- Summary: Rhoda AI (CEO Jagdeep Singh; Sunnyvale) pre-trains a Direct Video-Action (DVA) model on internet-scale video and post-trains on 1-10 hours of robot trajectory data ("FutureVision" is the platform name on rhoda.ai). Reuters/Bloomberg: $450M at $1.7B valuation; Khosla-backed per Tech Funding News. The company is NOT in companies.txt. news.json has only its 2026-10-13 touch-sensor item (rhoda-touch-only-manipulation-2026-10), no funding record.
- Primary: Business Wire release as syndicated at https://www.marketwatch.com/press-release/rhoda-ai-exits-stealth-with-450-million-series-a-to-bring-robots-out-of-the-lab-and-into-the-real-world-d028d9eb (listed, headline read only); Bloomberg https://www.bloomberg.com/news/articles/2026-03-10/ai-robotics-startup-rhoda-valued-at-1-7-billion-in-new-funding (paywalled); Yahoo https://finance.yahoo.com/news/rhoda-ai-raises-450-million-160945418.html (Reuters). Not read in full.
- Region: US. Confidence: Medium on the round (reputable press titles, release text not read). Suggest: add Rhoda AI as a company record with the March round, dated 2026-03-10, only if the owner wants backfill.

### NEW (from the Rhoda lead): Rhoda's DVA model goes live in production at a German automaker
- Headline: Rhoda AI says its video-trained robot is running in production at a large German carmaker, unpacking ball bearings for a drive-shaft line
- Date: 2026-12-18 (rhoda.ai blog)
- Summary: Rhoda says its Direct Video-Action (DVA) model is "now live in production at one of the world's largest automotive manufacturers, based in Germany, less than 12 months after our proof of concept at the same factory. This is not a pilot, POC, or demo." The robot unpacks ball bearings for a line making "tens of thousands of drive shafts a day"; the task has over a dozen steps incl. separating deformable/transparent plastic and paper and delivering bearings to machines; "more robots will come online in the coming weeks". Customer not named, no robot count, no success-rate/uptime figure given. Company-asserted, unaudited.
- Primary (READ): https://www.rhoda.ai/news/rhoda-model-live-on-factory-floor
- Second: none found (searched Google/Bing News, 7d).
- Region: US vendor, German deployment. Confidence: High that the company said it (primary read); the performance claims are the company's own.

### Lead 3 — FOUND, claim is company-only: Markov Robotics "M1" dexterous policy, demos on <100 hours of data
- Headline: Markov Robotics, a startup with no disclosed funding or team, says its dexterous robot policy handles unseen objects zero-shot and runs on five end-effectors and three robot bodies from one checkpoint, trained on under 100 hours of data
- Date: undated; landing page live 2026-12-19 (Vercel, no last-modified); X post date not seen. Lead says "M1 Preview"; the page shows demos labelled M1 (chess pieces, opening a fridge, twisting bottle caps with both hands, kitchen drawer, toast). The words "M1 Preview" do not appear in the page HTML I fetched.
- Summary: Claims on the page: "an intelligence for any dexterous task on any robot, using orders of magnitude less data"; "zero-shot mastery of objects and environments it has never seen"; "already five end-effectors and three robot bodies on a single checkpoint"; "Over 10 months, our research has unlocked entirely new scaling laws"; "All of these demos were done with a model trained on <100 hours of data." No success rates, trial counts, benchmark, paper, funding, team names or customers. Contact founders@mr.inc, site mr.inc, X @markovrobotics.
- Primary (READ): https://www.markovrobotics.com/ (= mr.inc). No independent press found in Google/Bing News for "Markov Robotics" (30d, 365d). 
- Region: unknown (not stated). Confidence: Low (single company page and social post; demos only). Not recommended as a news record unless a paper, numbers or funding appear; at most a watch-list line.

### Lead 5 — CONFIRMED (dated 12-12..12-14, just before the window; untracked): ATEC2026 final in Hong Kong, 447 teams, Tsinghua-led Team Qinglan wins $150,000
- Headline: Tsinghua's Team Qinglan wins the ATEC2026 embodied-AI final on Hong Kong's MacLehose Trail, from 447 teams worldwide
- Date: event 2026-12-12 and 12-13; CUHK release 12-13; Business Wire (Ant Group media contact) 12-14; China News Service 12-14
- Summary: ATEC2026 ("AI and Robotics Real-World Extreme Challenge", sixth ATEC edition, second year in Hong Kong) drew 447 teams and 769 participants; 20 finalists. Team Qinglan, a quadruped-robot team from Tsinghua University's Institute for AI Industry Research, took first place with 270.83 points and a prize of about HK$1.2M (US$150,000), after a 60-minute unassisted outdoor run (1 km course with slopes, stairs, grass, cobblestones; waste sorting; multi-robot firefighting). Organizers say the full sensor/operational dataset from all runs will be released to researchers. ATEC (Advanced Technology Exploration Community) was founded by Tsinghua, CUHK, Zhejiang, Xi'an Jiaotong, SJTU and Ant Group; Ant's CTO Zhengyu He was at the closing. Business Wire says the winning team is "researchers from Tsinghua University, HKU and other institutions"; ECNS names it Team Qinglan. The "Ant Group" link in the lead is real but it is a backer/co-founder of ATEC, not the sole organizer (CUHK + ATEC).
- Primary (READ): https://www.cpr.cuhk.edu.hk/en/press/cuhk-hosts-ai-and-robotics-real-world-extreme-challenge-for-second-consecutive-year/ (447 teams, 769 participants, HK$1.2M; 12 Dec) and https://www.cpr.cuhk.edu.hk/en/press/cuhks-atec2026-ai-and-robotics-real-world-extreme-challenge-concludes/ (champion; 13 Dec)
- Second (READ): https://www.ecns.cn/cns-wire/2026-12-14/detail-ihfnvnhe3786511.shtml (score 270.83); Business Wire https://www.businesswire.com/news/home/20261213511739/en/ATEC2026-Concludes-in-Hong-Kong-as-Autonomous-Robots-Tackle-Extreme-MacLehose-Trail-Final (read via Yahoo copy)
- Region: China (Hong Kong; Tsinghua/HKU winners; Ant/CUHK backers). Confidence: High. Low editorial weight: a competition, not a market/policy fact.

### Lead 6 — CONFIRMED with correction: Robocurve previews a large real-world robotics benchmark (72 teams, 58 institutions; "15 countries incl. US and China" NOT in the post)
- Headline: Robocurve previews an open-source real-world robotics benchmark built from 5,518 task submissions by 72 teams at 58 institutions, 570 shortlisted
- Date: 2026-12-18 (Robocurve blog post, authors Achu Menon and Jay Chooi)
- Summary: Robocurve (public benefit corporation that runs real-robot trials of frontier AI) ran a task-design program: teams submitted tasks simulated in Isaac Lab-Arena, a review agent plus double-blind human review screened them; 56 of 72 teams had at least one task shortlisted; 570 shortlisted tasks are being curated into a benchmark "to be open-sourced soon, paper on arXiv to follow", with real-world trials "in the coming months". Four sample tasks: seal a carton with a tape gun (SNU), turn on a heater only after removing a towel (AIM Intelligence), remove a gripper from a reBot arm with an electric screwdriver (Yale), peg a towel on a clothesline (independent). Top shortlist counts: UCL RoMA Lab 61, UCLA TAMS Lab 56, Jarvis 38, DORL Robotics 36, PINlab 34, then CMU RoboFab 22, MVP Group at UNC 20 - no Chinese institution is named in the leaderboard. The post says "around the world" and never states "15 countries" or names China; that claim is unverified here. Supported by Dream Labs and Coefficient Giving. The "jobs" category is tied to occupations totalling more than 500,000 US workers.
- Primary (READ): https://robocurve.org/blog/open-benchmark-preview/ (site home https://robocurve.org/ shows a real-robot capability chart: RoboDojo-RC Tier 1, 120 trials per config, GPT-6.2 Astra (Codex) 97.3%, Fable 5.2 (Claude Code) 89.0%, Gemini 4 Neon (Antigravity) 89.7%, Dream-1 59.5%, GR00T N1.7 9.5%, MolmoAct2 19.5%)
- Second: none. Related already tracked: 2026-11-25 Robocurve six-easy-tasks, 2026-12-15 Ora.
- Region: US-led (global teams). Confidence: High for the post's content; Low for "15 countries incl. China".
- Side lead (not fetched): 2026-12-03/04 Chinese press (Eastmoney, finance.eastmoney.com/a/202612043948014549.html) says 破壳机器人 Poke-Aurora is the best embodied model on Robocurve's real-robot leaderboard; Robocurve home lists "pokebot-logo". Worth a check as a China-side item (see below).

### Lead 7a — CONFIRMED: Midcentury launches "Matrix 3D Agent", a self-improving simulation-asset agent
- Headline: Midcentury launches Matrix 3D Agent, which builds physics-accurate simulation assets from video and says it beats OpenAI's GPT-6.x Astra on contact-surface coverage, 99.9% vs 59.7%, in a preliminary test of 12 industrial assets
- Date: 2026-12-18 (Midcentury research blog, "The Midcentury Team")
- Summary: Matrix "autonomously designs and runs physics experiments, evaluates its hypotheses against real-world data and turns discoveries into reusable modeling and calibration skills", with a tree-structured skill library and eight reconstruction checks (scale, shape, surface relief, affordance, clearance, part structure, contact geometry, material). Preliminary result: across 12 industrial assets (one working part each, equal weight) 99.9% of the part surface within 2 mm of a collision shape vs 59.7% for Astra, a 40.2-point gap. The post itself cautions the comparison is not like-for-like: Astra got one reference photo, Matrix got additional observations, multiple passes and human fine-tuning, and "we haven't confirmed which runs were scored". Another target: halve a drawer's middle-rail position error from 14 mm to 7 mm over eight passes. Inspired by Karpathy's autoresearch. Builds on Midcentury's Akari (Oct 21) and RoboDeploy-0 (12-14, already tracked).
- Primary (READ): https://www.midcentury.xyz/blog/matrix-3d-agent
- Second: none beyond a link-aggregator (howl.link / X post).
- Region: US. Confidence: High (primary read) that it was announced; Low-Medium on the 99.9% vs 59.7% as a capability fact (self-reported, preliminary, unmatched inputs).

### Lead 7b — REJECTED as new: Generalist AI one-demo learning is GEN-1.5 (2026-08-19); GEN-1.6 (2026-12-08) already tracked
- Generalist's own blog (generalistai.com) shows nothing newer than 2026-12-08 (GEN-1.6: beats GEN-1.5 with 1.4% of the compute, 1 day instead of 8 months; waitlist). The "one-shot learner" post is GEN-1.5, 2026-08-19 ("in-context learn a new task from as little as 12 seconds of demonstration data - or adapt with 1 to 10 gradient steps"; Wired coverage 08-19). Generalist raised ~$200M at ~$3B valuation reported 2026-08-24/25 (SiliconANGLE, TechCrunch). No Generalist item in the 12-16..12-19 window found.
- Primary (READ): https://generalistai.com/ (blog index), https://generalistai.com/blog/gen-1.5 (not opened). Confidence: High that nothing new exists on their blog.

### Lead 8 — REJECTED as new: Path Robotics $150M Columbus expansion is already tracked (path-robotics-columbus-expansion-2026-12, dated 2026-12-14)
- Tracked record cites the 2026-12-14 release https://markets.businessinsider.com/news-release/2026/12/14/3421047/0/en/path-robotics-to-invest-150-million-create-750-jobs-in-the-columbus-region-fp6iat . Series E (11-10), Anduril Arsenal-2 (12-10) and Keel weld cell (12-16) are all tracked. Nothing to add.

### Lead 9 — PARTLY NEW: Agility "Prototype to Mass Production" post (2026-12-18) says the CES Digit 5 is a prototype entering EVT; DVT in 2028; Salem not mentioned
- Headline: Agility says the Digit 5 it shows at CES is a prototype now moving into engineering validation (EVT), with design-complete (DVT) expected in 2028 and safe human detection still backed by light curtains
- Date: 2026-12-18 (Agility "Insight" blog); CES booth #10502, Jan 6-9, 2027
- Summary: Agility lays out prototype -> EVT -> DVT -> PVT. Customer access to Digit 5 EVT units still targeted for 1H 2027 and general availability by end of 2027 (the post puts DVT, "pencils down", in 2028 - the sequence is as stated, not reconciled by Agility). Safety system targets Performance Level d under ISO 13849-1 (about one dangerous failure per million hours). Today the prototype "relies on external safeguards, such as light curtains" while it collects data to trust onboard human detection. Agility cites ~80,000 cumulative operating hours across all Digit generations, including ~16,000 on Digit 4 and 5 from April to December 2026 (powered-on time, productive and non-productive). Safety-rated parts make Digit 5 "somewhat heavier, more expensive, and more power-hungry". Forward-looking-statement disclaimer cites the SPAC proxy (Churchill Capital Corp XI). No Salem/RoboFab content in the post.
- Primary (READ): https://www.agilityrobotics.com/content/prototype-to-mass-production
- Second: none. Related tracked: 2026-12-16 Agility $300M+ conditional Digit 5 orders; 2026-09-15 Digit 5 unveiled; 2026-10-06 investor day.
- Region: US. Confidence: High (primary read). Operating-hours figure is the company's own and counts powered-on time.

## NEW ITEMS (beyond the nine leads)

### Policy A — BIS opens company-specific onshoring agreements for Section 232 drone (UAS) tariffs
- Headline: Commerce opens applications for company-specific onshoring agreements that cut Section 232 tariffs on imported drones and drone parts
- Date: 2026-12-15 (Federal Register notice, 91 FR 82735-82737, FR Doc 2026-25491, BIS docket 261210-0011); applications accepted on or after 2026-12-15
- Summary: Implements the onshoring clause of Proclamation 11055 (Aug 13, 2026; 91 FR 53699; already tracked as proc-11055-drone-tariffs-2026). Per the notice's recap of the proclamation: 100% tariff on UAS over 25 kg, UAS with thermal imaging, their parts and docking stations from Sept 3, 2026 (Feb 9, 2027 for firms on DoW's Blue UAS Cleared List/Framework or FCC's Conditional Approval List); 25% on UAS of 25 kg or less without thermal imaging from Sept 3, 2026; 25% on parts for >25 kg UAS used in retail delivery, agriculture or DoW sales, effective Feb 9, 2027. A company whose onshoring plan Commerce approves may import covered products and production equipment, in volumes matching the planned US factory's annual output, without Section 232 duties while the facility is under construction. Factors: whether DoW/DHS already granted a Conditional Approval, construction start date, commercial reasonableness of timeline/milestones, annual output, and how the tariff benefit is allocated among applicants. Applications by email to BIS; forms at bis.gov/232.
- Primary (READ): https://www.federalregister.gov/documents/2026/12/15/2026-25491/procedures-to-apply-for-company-specific-onshoring-agreements-to-obtain-tariff-adjustments-for-uas (full text read via https://www.federalregister.gov/documents/full_text/text/2026/12/15/2026-25491.txt)
- Region: US policy (drones; relevant to delivery-drone makers Zipline/Wing and DJI-dependent supply chains). Confidence: High. Robotics relevance: adjacent (drones), same Section 232 machinery that a robotics proclamation would use.

### Policy B — BIS adds 47 entities to the Entity List for AI-chip and server diversion (no robot makers named)
- Headline: BIS adds 47 entities in 12 jurisdictions to the Entity List for diverting advanced AI chips and servers; three are in China
- Date: public inspection 2026-12-18; scheduled FR publication 2026-12-22 (RIN 0694-AK61, docket 271217-0005); effective 2026-12-18
- Summary: Final rule adds 47 entities under Brazil, China, France, Indonesia, Japan, Malaysia, Pakistan, Singapore, South Korea, Taiwan, Thailand and the UAE, and modifies three existing entries (two Malaysia, one Singapore). China-destination additions named in the text: Alprotek Technology Limited, Global Chip Limited, Wild Bidder Limited. Reasons: diversion of advanced semiconductors/servers "used to develop cutting edge super intelligence technology" and "provision of a significant volume of compute to remote end users of concern". Presumption of denial. The text contains no mention of robots, humanoids or drones. Context only: pairs with the tracked 12-16 item on Chinese military tenders asking for Nvidia chips.
- Primary (READ): https://public-inspection.federalregister.gov/2026-26009.pdf (HTML: https://www.federalregister.gov/public-inspection/2026-26009/additions-and-revisions-to-the-entity-list)
- Region: US/China. Confidence: High on content. Relevance to robotics: Low (compute controls only). Suggest skip unless the site tracks export-control context.

### Policy C — BIS corrects its DPAS black-mass rule to cover whole end-of-life lithium-ion batteries
- Headline: Commerce widens the "black mass" definition in its scrap-export allocation order to include whole end-of-life lithium-ion batteries and processed battery scrap
- Date: public inspection 2026-12-18; scheduled FR publication 2026-12-22; comments due 30 days after publication; rule runs through 2027-08-27
- Summary: Correction to the Aug 6, 2026 temporary final rule (91 FR 50701) that requires US sellers of black mass and tungsten waste/scrap to allocate 100% of monthly sales to US persons unless BIS grants an adjustment (effective Aug 27, 2026). The correction fixes a definition that "inadvertently only referenced shredded lithium-ion battery scrap", adds definitions for lithium-ion battery scrap and end-of-life lithium-ion battery, and lengthens the info required for DPAS license requests (Schedule B code, material description, quantity and value). Regulations.gov ID BIS-2026-0364. No robot mention; battery-materials supply chain context.
- Primary (READ): https://public-inspection.federalregister.gov/2026-26073.pdf ; original rule https://www.federalregister.gov/documents/2026/08/06/2026-16078/dpas-directive-allocation-order-and-additional-requirements-for-recoverable-critical-minerals-and
- Region: US. Confidence: High. Robotics relevance: Low (battery supply chain). Suggest skip or one line.

### Policy D — FCC final rule lets drones operate in the 800 MHz cellular band (effective 2027-01-19)
- Headline: FCC's final rule permits airborne drone operations in the 800 MHz Cellular band, effective January 19, 2027
- Date: published 2026-12-18 (91 FR 83777, FR Doc 2026-25770)
- Summary: "Unleashing American Drone Dominance" rule modifies the ban on airborne use of 824-849 and 869-894 MHz and adds a table footnote letting UAS operate on a primary mobile-service basis in the band. Distinct from the already-tracked 2026-11-19 FCC 450 MHz / 24 GHz item.
- Primary (READ via API abstract): https://www.federalregister.gov/documents/2026/12/18/2026-25770/unleashing-american-drone-dominance-spectrum-rules-and-policies-for-the-operation-of-unmanned
- Region: US. Confidence: High on the rule; Medium on relevance (drone spectrum, not ground robots).

### Extra A — OpenAI's Skydive drives a real two-arm robot in a Tutor Intelligence demo
- Headline: OpenAI's Skydive computer-use model placed a block in a box with a real dual-arm robot on its first try in about 66 seconds, through a click-button teleoperation screen
- Date: OpenAI launched Skydive for Mac 2026-12-14; demo reported 2026-12-15 (just before the window; nothing about Skydive in tracked news.json)
- Summary: Tutor Intelligence CEO Josh Gruenstein ran the demo: four live camera feeds on the left of the screen, buttons for move/rotate/gripper on the right; each button press moves the arm 40 mm, so it suits only basic tabletop work, not force control or precision. He said ~5 view-and-click cycles per second may be enough to control a robot and called Skydive "a foundation model for robots". The report says OpenAI's fastest mode is 26x faster at clicking than the prior solution; Tutor Intelligence has raised $75M (Series B tracked 2026-11-02). NVIDIA's SuperSONIC page also uses "Skydive (GUI)" as a System 2 agent, so the two stories connect. Fortune (12-16): Skydive fuels talk of a "ChatGPT moment" for robotics.
- Primary: not found (openai.com/index/skydive returned 404; try openai.com announcement for Skydive for Mac). Secondary (READ): https://www.tokenpost.com/news/technology/75414 (crypto-news site; Medium-Low reliability). Other: BigGo/Fortune headlines (not read).
- Region: US. Confidence: Medium-Low (secondary only, single demo, company-run).

### Extra B — SERES' AIROB shows Brio, a consumer wheeled-leg quadruped built with ByteDance's Volcano Engine
- Headline: Seres' robotics brand AIROB unveils Brio, a consumer wheeled-leg quadruped robot powered by ByteDance's Doubao model, with no price, specs or launch date
- Date: 2026-12-17 (Volcano Engine FORCE conference, Shanghai). The 12-14 AIROB brand launch is tracked (seres-airob-robot-brand-2026-12); the Brio product is not.
- Summary: Brio has two small display "eyes", wheels at the leg ends, 8 selectable personality types, memory of family members' habits; on-device perception/motion control, with complex tasks handed to Volcano Engine's cloud AI running Doubao. CnEVPost says specifications, pricing and launch timeline are undisclosed. Seres (HKEX: 9927) signed an embodied-AI cooperation agreement with Volcano Engine in Oct 2025.
- Primary: not found (AIROB / Volcano Engine). Secondary (READ): https://cnevpost.com/2026/12/17/seres-robotics-brand-airob-unveils-brio/ ; Gasgoo https://autonews.gasgoo.com/articles/news/seres-airob-unveils-first-consumer-grade-quadruped-robot-brio-2133856818459504641 (403 to curl)
- Region: China. Confidence: Medium (reputable press on a public launch event).

### Extra C — Deere paid $251M for Orchard Robotics, a filing shows (price not in the tracked 11-19 record)
- Headline: Deere paid $251 million for crop-intelligence startup Orchard Robotics, a filing shows
- Date: 2026-12-18 (AgFunderNews). The acquisition itself is tracked (deere-acquires-orchard-ai-2026-11, 2026-11-19) without a price.
- Primary: the Deere filing - not identified; AgFunderNews article 403-blocked to curl, so only the headline and snippet were seen. Source: https://agfundernews.com/deere-paid-251m-for-crop-intelligence-startup-orchard-robotics-filing-shows
- Region: US. Confidence: Medium (headline from a specialist outlet citing a filing; filing not read). Check which Deere filing (10-K/10-Q/8-K) and whether $251M is cash or total consideration before use.

### Extra D — NDRC opens first 10 "landmark" application scenarios to private firms, including embodied AI in urban chemical parks
- Headline: China's NDRC lists 10 landmark application scenarios open to private firms, among them brain-computer-interface validation and embodied AI in urban chemical parks
- Date: reported 2026-12-18 (Xinhua via 21st Century Business Herald / Tencent News); meeting date "recent"
- Summary: At a matchmaking meeting on private-firm participation in scenario building, NDRC released the first batch of 10 flagship scenario projects, incl. new-type energy storage, global pharma-health full chain, BCI full-ecosystem validation, "urban chemical park embodied intelligence and digital integration" and Xiong'an citywide digital governance. No quantities, funding or named firms in the excerpt read.
- Primary: NDRC release not located. Secondary (READ): https://news.qq.com/rain/a/20261218A09ZEN00 (cites Xinhua). Region: China. Confidence: Medium. Low specificity.

### Extra E — Statistic caution: "Physical AI companies raised $13.9B in 2026" is one columnist's tracker, not PitchBook/F-Prime
- Forbes (John Koetsier, 2026-12-17; Yahoo copy READ): "Humanoid robot makers raised $13.9 billion across 140 rounds in 2026 so far, according to my HumanoidMegaHub funding tracker. Physical AI companies ... raised just as much: $13.9 billion in 235 rounds." The two $13.9B figures are separate categories (humanoid makers; robot brains/data/world-model/software firms) from one author's tracker. Do not compare with PitchBook's $50.4B through September (tracked 12-03) or F-Prime's $60.7B projection (tracked 11-22): scopes differ. The same article cites "Current Robotics" tests of 4 real robots (incl. a Unitree G1): GPT-6.3 Astra 67.8% of tasks zero-shot vs 45.6% for the prior version, Claude Fable 5.2 27.2% - I could not find Current Robotics' own publication (currentrobotics.ai is a parked domain for sale); treat as unsourced.
- Source: https://finance.yahoo.com/technology/ai/articles/physical-ai-companies-raised-13-025330508.html . Confidence: Medium for the tracker figures as the author's own; Low for the Current Robotics numbers.

### Extra F — Small funding/product briefs found, not read in depth (all Medium-Low; headline plus release existence only)
- Artly (robot barista; AI that trains its coffee robots) closes $8.8M, total $23M - 2026-12-17/18; PR Newswire https://www.prnewswire.com/news-releases/artly-closes-8-8-million-funding-round-bringing-total-investment-to-23-million-302970249.html ; GeekWire https://www.geekwire.com/2026/robotic-barista-maker-artly-raises-8-8m-to-sell-the-ai-that-trains-its-coffee-robots/
- Axis Robotics $12M seed ("compounding data engine for physical AI") - 2026-12-18; https://yellow.com/press-releases/axis-robotics-12m-seed-round-physical-ai (press-release host, low reliability)
- Flexxbotics $6M seed (factory-robot autonomy) - 2026-12-16; https://app.dealroom.co/news/note/flexxbotics-raises-6m-seed-to-make-factory-robots-more-autonomous
- INLIF Limited (Nasdaq: INLF) says six-axis robot framework agreements now total about US$41M over three years - 2026-12-16 Form 6-K (StockTitan listing); framework agreements are non-binding indications, not orders.
- Hyundai WIA and CarbonSix to develop factory physical AI - 2026-12-16 (Manufacturing Dive headline only). Teradyne Robotics opens a Bengaluru R&D hub - 2026-12-18 (The Tribune headline only).
- "U.S. Military spends $70M to purchase FLIR Centaur mobile robots" (The Robot Report, 2026-12-18): could not open (403) and found no Teledyne FLIR/DoD primary; if used, find the contract notice and write any IDIQ value as a ceiling.
- DZYNE $500M Army counter-drone award (DefenseScoop 12-18) and Marcurius $28M DoD USV contract (12-17): adjacent defense autonomy; primaries not read.

### Bills (Congress.gov API, read) - low robotics relevance
- H.R. 11537 (introduced 2026-12-17, Rep. Everton Blair [D-GA-13], referred to House Judiciary): bars heads of federal law enforcement agencies from acquiring or operating certain autonomous weapons. https://www.congress.gov/bill/119th-congress/house-bill/11537
- S. 5996 (introduced 2026-12-16, Sen. Mark Kelly [D-AZ], referred to Armed Services): evidence-based safety cases for AI systems in high-risk military missions. https://www.congress.gov/bill/119th-congress/senate-bill/5996
- S. 6050 (introduced 2026-12-17): expands DOE authority to counter threatening UAS at critical facilities (title only; sponsor not read). 
- Tracked H.R. 11455 (the critical-infrastructure robots bill): AUVSI's 12-18 release headline calls it the "No Trojan Robots Act" (trade press; not verified). NEEDS CHECKING on https://www.congress.gov/bill/119th-congress/house-bill/11455 : short title, introduction date, sponsors. The Congress.gov API returned no data for it on my call (DEMO_KEY rate limit or title not yet indexed).

## REJECTED / STALE (do not add)
- Galbot ">$300M, valuation record" in the IT Juzi weekly (Sohu, dated 2026-12-19 15:27): the round led by China Mobile Chain Leader Fund was reported 2025-12-18/19 (East Money https://finance.eastmoney.com/a/202512193596326936.html ; PR Newswire release, Yahoo copy dated 2025-12-19). Same $300M, ~RMB 20B (~$3B) valuation, same investor mix. The weekly re-prints a year-old round as this week's. Galbot's 2026 rounds were Jan-Mar (≈RMB 2.1B in Jan; "nearly 5 billion yuan in three months" per Gasgoo 2026-03-03).
- Rhoda AI $450M Series A at $1.7B: 2026-03-10 (see Lead 4).
- Path Robotics $150M Columbus expansion: tracked 2026-12-14. Zipline $1.5B/$21.5B round: tracked 2026-11-05.
- Generalist AI one-demo learning (GEN-1.5): 2026-08-19; GEN-1.6 tracked 2026-12-08.
- HII "largest foreign order in 25 years": 2026-11-24 (UK £142M/$186M REMUS 620), re-surfaced 12-17/18 in a year-end HII release. Huayan Robotics (HKEX 1021) item: PR is dated 2026-05-05; listing was 2026-03-30. 36Kr items on PaXini (Pre-A, tens of millions yuan) and Daimon (two angel+ rounds) carry old article IDs and conflict with the tracked 12-14 Daimon round; Bing re-dated them to 12-18/19.
- Bing news results are NOT date-filtered and several (Galbot, Huayan, 36Kr) showed month-day only for prior-year or prior-month items; always read the year.

## ALREADY IN THE WORKING-TREE news.json / policies.json (uncommitted, added by the scrape or another session) as of this sweep
- amazon-zipline-drone-agreement-2026-12 (Lead 1), nvidia-gear-supersonic-g1-2026-12 (Lead 2), rhoda-dva-live-german-automaker-2026-12 (Lead 4 new part), agility-digit5-evt-dvt-timeline-2026-12 (Lead 9), x-humanoid-wheeled-gen3-models-2026-12, china-humanoid-standards-system-guide-2026-12, hr11455-robots-critical-infrastructure (policies.json). recent-titles.txt predates these; do not double-add.
- NOT in news.json or policies.json when checked: Robocurve open-benchmark preview (12-18), Midcentury Matrix 3D Agent (12-18), ATEC2026 result (12-13), BIS UAS onshoring notice (12-15), BIS Entity List additions (12-18), BIS DPAS correction (12-18), FCC 800 MHz drone rule (12-18), SERES Brio (12-17), Skydive/Tutor demo (12-15), NDRC scenarios (12-18), Orchard $251M price.

## NOT FOUND (searched, nothing in window)
- No new Section 232 robotics/industrial-machinery action, no executive order on robotics, no BIS robot-specific export rule, no NDAA passage (House rejected 12-16, tracked), no IFR/A3/NBS/Counterpoint statistic dated 12-16..12-19 beyond what is tracked, no new HKEX/STAR robot listing in window found (Rayson, a chipmaker, debuted 12-18 - not a robot firm), no magnet/reducer/actuator supply-chain news in window beyond tracked items.
- Blocked to curl (403): Forbes, The Robot Report, AgFunderNews, Gasgoo, The Defiant, war.gov/defense.gov contracts, research.nvidia.com. WebSearch was not used (instructions: stale).

## RANKING FOR THE OWNER (new, not tracked, most useful first)
1. Robocurve benchmark preview (12-18) - High, primary read; correct the "15 countries incl. China" claim (not in the post).
2. BIS UAS onshoring-agreement notice (12-15) - High, primary read; completes the tracked Proclamation 11055 record.
3. Midcentury Matrix 3D Agent (12-18) - High that it launched; 99.9% vs 59.7% is self-reported and unmatched.
4. ATEC2026 final (12-12/13) - High; competition result, China-led winners.
5. SERES Brio (12-17) - Medium; consumer quadruped with ByteDance model.
6. Skydive/Tutor demo (12-14/15) - Medium-Low; no primary.
7. Orchard $251M price (12-18) - Medium; read the filing first.
8. NDRC scenario list (12-18) - Medium, low specificity.
9. FCC 800 MHz drone rule, BIS Entity List and DPAS correction - High on facts, low robotics relevance.
10. Markov Robotics - Low; watch-list only.

## LATE ADDITIONS

### Extra G — Anduril says its FQ-44 Fury drone is ready for scaled production at Arsenal-1 in Ohio
- Headline: Anduril says it will raise FQ-44 Fury output at its Arsenal-1 plant in Ohio next year
- Date: 2026-12-17 (Anduril announcement as reported by Defence Industry Europe; the Dealroom/Digg items on 12-16/17 cover the same news)
- Summary: Per the report: Air Force production contract for the FQ-44 in June 2026, under eight months after the YFQ-44A first flew; Arsenal-1 began building prototypes in March; first Ohio-built Fury came off the line in July, 557 days after the site was announced; 406 days from first flight to a combat-capability demonstration at the Air Force's Emerald Flag exercise (live-target shot; AMRAAM fired with an F-15EX directing, per The Defense Watch). No unit counts, rate or contract value given. Not in tracked news.json (no "Fury"/"Arsenal-1" records; Arsenal-2/Path Robotics is tracked).
- Primary: Anduril's own post (t.co link in the report) not opened. Secondary (READ): https://defence-industry.eu/anduril-industries-says-fury-combat-drone-is-ready-for-scaled-production-at-ohios-arsenal-1-facility/
- Region: US. Confidence: Medium (specialist press relaying company statements). Adjacent to robotics (defense autonomy).

### Extra H — Hyundai raises its planned Saemangeum AI data center to $7.39B and lists a robot factory in the same "AI Valley"
- Date: 2026-12-18 (AI Insider, citing Hyundai Motor Group)
- Summary: Planned spend up from $4.28B to about $7.39B after added investors; construction from March 2027 (subject to approvals), completion targeted 2029; compute for robotics, autonomous driving, physical AI, manufacturing AI. The Saemangeum AI Valley also includes a planned robot manufacturing factory, a $254M solar project and hydrogen projects. Investment agreements signed with the Saemangeum Development and Investment Agency, Jeonbuk State, Gunsan City. No robot-factory capacity or date in the article.
- Secondary (READ): https://theaiinsider.tech/2026/12/18/hyundai-expands-investment-in-ai-data-center-plan-to-7-39b-to-support-robotics-and-autonomous-driving/ ; also Interesting Engineering 12-18. Primary (Hyundai release) not read. Region: Korea. Confidence: Medium.

### Extra I — Possible correction: Dealroom headline "DeepSeek backs robot-brain startup Grid Robotics at $70M" (2026-12-18)
- The tracked record lige-wanwu-deepseek-hongshan-2026-12 (12-17) says "no amount was disclosed". Dealroom (403 to curl, headline only) puts "$70M" on what is probably the same company (Lige Wanwu / 理格万物, English name possibly Grid Robotics); whether $70M is the round or the valuation is unknown. Chinese sources: Ifeng https://tech.ifeng.com/c/8yvNImlRAlN (12-17), Sina "独家|理格万物首轮融资完成". Needs a read of the Ifeng/36Kr piece before any change. Confidence: Low.

### Extra J — UBTech order flow (not tracked since 2026-11-29); primaries (HKEX announcements) not found
- CLS (Caixin-style wire "财联社", read) 2026-12-18: UBTech disclosed on 2026-12-07 a sales contract of over RMB 500M for humanoids ("largest single order in the industry recently"); year-end order book close to RMB 1.4B, about 59% from data-collection centres; 2026 shipment guidance 6,000-7,000 units; Walker S3 domestic-parts rate above 93%; H1 2026 revenue RMB 1.269B (+104.2%), gross margin 35.0% to 44.7%, full-size humanoid revenue RMB 590M (+1,445%) on 921 units; with China Telecom (Tianyi), a "Xiaoyou" store-assistant robot to roll out to "tens of thousands" of telecom outlets, and an agreement aiming at 1 million home companion robot terminals within three years (aspiration, not an order). URL: https://www.cls.cn/detail/2565762
- Smaller in-window reports: RMB 50M industrial-humanoid sales contract (leaderobot.com 12-16 https://www.leaderobot.com/news/11526 - page text not extracted); "two humanoid orders worth over RMB 200M" (Ad Hoc News 12-17, aggregator); shareholders approved bank credit applications (12-19). Confidence: Medium for the CLS figures (reputable wire quoting company disclosures); Low for the aggregator items. The 12-07 >RMB 500M contract is outside the window but absent from news.json; worth a look at the HKEX announcement.

### Extra K — Statistic traced: "ex-China humanoid costs $131K vs $46K" is a Morgan Stanley estimate from December 2025, not new
- A Sohu article dated 2026-12-19 (https://www.sohu.com/a/1115678250_123083498, read) presents it as circulating: Optimus-class bill of materials about $46K with Chinese parts vs $131K without; 28-40 actuators per humanoid; actuator about $22K vs $58K; joint actuators about 60% of cost. It attributes the detail to Morgan Stanley, with The Economist (Dec 3) and Crypto Briefing commentary.
- Trace: the same Morgan Stanley figures were reported by the South China Morning Post on 2025-12-21 ("Building a humanoid robot without China? Then you better bring a bigger wallet") and again 2026-02-03 (Interesting Engineering; Chosun Ilbo). I did not open the SCMP article (403) or locate the Morgan Stanley note. Period: December 2025 estimate; scope: an Optimus-class humanoid. Do not cite as a December 2026 finding. Confidence: Medium on provenance.

### Extra L — Circulating items not traced (do not use without a source)
- "29 robot companies went bankrupt in 2026" (sdenews.cn 2026-12-16 headline only). "Goldman: global humanoid shipments to double in 2027; industrial use leads" (BlockBeats 12-16 / MSN 12-17, headline only; Goldman's Unitree Sell initiation is tracked 11-27). Xiaomi dexterous-hand lead Lu Zeyu reportedly returning to Tesla (iheima 12-17, personnel rumor). "Top 10 embodied-brain firms took RMB 66.8B in 2026" (Sohu 12-18 headline only).
- Foundation: Business Insider 2026-12-17 "This thing is not going to Mars: inside the turmoil at humanoid robotics startup Foundation" and Forbes 2026-12-14 "Eric Trump-backed robot startup scrambles to court $150M lifeline as employees depart" - new reporting on a company with 22 tracked records; Base Group $150M tracked 11-19. Headlines only (paywalled/403).
