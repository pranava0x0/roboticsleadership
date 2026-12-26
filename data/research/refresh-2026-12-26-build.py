"""Curate the 2026-12-26 refresh into news.json / policies.json.

Re-runnable: records already present (by id) are skipped, scraped candidates
listed in DROP are removed only if still flagged for review.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEWS = ROOT / "docs/data/news.json"
POL = ROOT / "docs/data/policies.json"

NEW_NEWS = [
    {
        "id": "xpeng-gu-jie-robotics-full-time-2026-12",
        "date": "2026-12-25",
        "title": "XPeng moves vice president Gu Jie off its powertrain centre to run robot hardware and mass production full time",
        "summary": "Gu Jie, an XPeng vice president who has run the carmaker's powertrain centre, no longer leads it and will work full time on the robotics business, in charge of the hardware system and getting robots into mass production, CNMO reported, citing Yijian Auto. In June he had been given two robotics engineering departments on top of the powertrain job, reporting to chairman He Xiaopeng, who heads the robot centre. The report says the robot R&D team is expected to pass 1,000 people in 2027. XPeng has said it plans IRON deliveries outside China in the second half of 2027.",
        "category": "Competitive",
        "source": "CNMO, via QQ News",
        "source_type": "Secondary",
        "source_url": "https://news.qq.com/rain/a/20261225A09R2500",
        "companies": ["xpeng-robotics"],
        "policies": [],
        "themes": ["china-scale", "industrial-deployments"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["xpeng", "humanoid", "mass-production", "leadership", "china"],
        "sources": [
            {"url": "https://news.qq.com/rain/a/20261225A09R2500", "label": "CNMO, citing Yijian Auto (Chinese)"},
            {"url": "https://cnevpost.com/2026/12/25/xpeng-accelerates-robotics-talent-buildup-rd-team-1000-2027/", "label": "CnEVPost, citing 21st Century Business Herald"},
        ],
    },
    {
        "id": "moke-robotics-angel-plus-2026-12",
        "date": "2026-12-25",
        "title": "Beijing's Moke Robotics, founded in April, raises an angel-plus round of several hundred million yuan for an embodied foundation model",
        "summary": "Moke Robotics (Muka Robotics), set up in Beijing in April 2026 to build a foundation model for robots, has closed an angel-plus round that STAR Market Daily put at several hundred million yuan. DeepTech, which interviewed the two founders, describes it as the third round in under eight months and gives several hundred million yuan as the total for all three, so the size of this round is unclear. No valuation was given.",
        "category": "Funding",
        "source": "STAR Market Daily, via QQ News",
        "source_type": "Secondary",
        "source_url": "https://news.qq.com/rain/a/20261225A0CFLG00",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "foundation-models"],
        "sentiment": "Positive",
        "confidence": "Medium",
        "tags": ["funding", "angel", "foundation-model", "beijing", "china"],
        "sources": [
            {"url": "https://news.qq.com/rain/a/20261225A0CFLG00", "label": "STAR Market Daily (Chinese)"},
            {"url": "https://www.sohu.com/a/1119701726_122014422", "label": "DeepTech interview with the founders (Chinese)"},
        ],
    },
    {
        "id": "ace-robotics-dual-brain-launch-2026-12",
        "date": "2026-12-25",
        "title": "Shanghai's ACE Robotics shows retail, hotel and patrol robots run by a general model plus its Kairos 3.2 world model",
        "summary": "At a Dec 25 launch ACE Robotics showed XiaoMan for unattended retail, XiaoXin for hotels and XiaoTu, a navigation system for quadrupeds, all built on what it calls a dual-brain design: a general model plans the task and its Kairos 3.2 world model handles prediction and execution on the robot. C114 reported that XiaoMan is in convenience stores run by China Petroleum and two other chains, and that ACE is working with one operator on a deployment of several thousand robots; neither company gave a date or contract value.",
        "category": "Deployment",
        "source": "Pandaily",
        "source_type": "Secondary",
        "source_url": "https://pandaily.com/ace-robotics-xiaoman-xiaoxin-xiaotu-robots-dual-brain-architecture",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "foundation-models", "industrial-deployments"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["world-model", "retail", "service-robots", "quadruped", "china"],
        "sources": [
            {"url": "https://pandaily.com/ace-robotics-xiaoman-xiaoxin-xiaotu-robots-dual-brain-architecture", "label": "Pandaily, citing China Youth Daily and C114"},
        ],
    },
    {
        "id": "moonshot-kimi-embodied-team-2026-12",
        "date": "2026-12-24",
        "title": "Moonshot AI, maker of the Kimi chatbot, has formed a robotics research team of about 10, LatePost reports",
        "summary": "LatePost reported that Moonshot AI has set up an embodied-AI research team of about 10 people, most of them from Kimi's multimodal pre-training team, and has bought robot arms to test a general model driving a manipulator. Moonshot has not announced it and no budget or product date was reported. It would join other Chinese model labs moving toward robot models.",
        "category": "Research",
        "source": "LatePost, via ifeng",
        "source_type": "Secondary",
        "source_url": "https://tech.ifeng.com/c/8z8WXh7gHAq",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "foundation-models"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["foundation-model", "llm-labs", "embodied-ai", "china"],
        "sources": [
            {"url": "https://tech.ifeng.com/c/8z8WXh7gHAq", "label": "ifeng, citing LatePost (Chinese)"},
            {"url": "https://www.tmtpost.com/nictation/8252360.html", "label": "TMTPost, citing LatePost (Chinese)"},
        ],
    },
    {
        "id": "neros-bandit-interceptor-shipping-2026-12",
        "date": "2026-12-23",
        "title": "Neros says its Bandit counter-drone interceptor is shipping to SOCOM, the Marine Corps and Ukraine",
        "summary": "Torrance drone maker Neros announced on Dec 23 that Bandit, an interceptor built to bring down drones up to Shahed size, is being delivered to US Special Operations Command, the Marine Corps and units in Ukraine. Neros had said it would be in combat use by the end of 2026. The announcement names no quantity, price or contract.",
        "category": "Deployment",
        "source": "DroneXL",
        "source_type": "Secondary",
        "source_url": "https://dronexl.co/2026/12/24/neros-bandit-interceptor-shipping-ukraine-socom-marines/",
        "companies": [],
        "policies": [],
        "themes": ["defense-procurement", "us-supply-chain"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["drones", "counter-uas", "defense", "ukraine"],
        "sources": [
            {"url": "https://dronexl.co/2026/12/24/neros-bandit-interceptor-shipping-ukraine-socom-marines/", "label": "DroneXL, on Neros's announcement"},
        ],
    },
    {
        "id": "dji-ninth-circuit-mandamus-calendar-2026-12",
        "date": "2026-12-22",
        "title": "Appeals court puts DJI's bid to force an FCC ruling on its February calendar and keeps DJI's lawsuit paused",
        "summary": "The Ninth Circuit ordered DJI's petition, which asks the court to make the FCC rule on the company's challenge to its Covered List treatment, onto the February 2027 calendar under the rule for cases that must be heard within a set time. A day later the same three judges kept DJI's February lawsuit against the agency (No. 26-1029) on hold until the petition is decided. Neither order rules on whether DJI belongs on the list; DJI's new products have been kept from FCC authorization since December 2025.",
        "category": "Policy",
        "source": "DroneXL",
        "source_type": "Secondary",
        "source_url": "https://dronexl.co/2026/12/24/dji-ninth-circuit-stays-lawsuit-expedites-mandamus-february-2027/",
        "companies": [],
        "policies": ["fcc-covered-list-robots-inverters-2026"],
        "themes": ["policy-momentum", "china-scale"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["dji", "fcc", "covered-list", "courts", "drones"],
        "sources": [
            {"url": "https://dronexl.co/2026/12/24/dji-ninth-circuit-stays-lawsuit-expedites-mandamus-february-2027/", "label": "DroneXL, with links to the orders and filings"},
        ],
    },
    {
        "id": "japan-fy2027-defense-budget-drones-2026-12",
        "date": "2026-12-25",
        "title": "Japan's Cabinet approves a record ¥13.39 trillion defence budget with about ¥400 billion for drones",
        "summary": "The FY2027 defence budget approved on Dec 25 is the first under the security documents revised on Dec 18 and lists drones and AI among its priorities. The Economic Times reports ¥400 billion (about $2.5 billion) for developing and mass-producing drones for reconnaissance, targeting and attack, and a new naval unit for unmanned vehicles; Jiji reports ¥3 billion of it for drones that can be built cheaply in large numbers. The drone figure is from press reports rather than the ministry's document, and the Diet still has to pass the budget.",
        "category": "Geopolitics",
        "source": "The Economic Times",
        "source_type": "Secondary",
        "source_url": "https://economictimes.indiatimes.com/news/defence/japan-clears-record-82-8-billion-defence-budget-as-china-tensions-intensify/articleshow/137035911.cms",
        "companies": [],
        "policies": [],
        "themes": ["defense-procurement", "policy-momentum"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["japan", "defense-budget", "drones", "unmanned-systems"],
        "sources": [
            {"url": "https://economictimes.indiatimes.com/news/defence/japan-clears-record-82-8-billion-defence-budget-as-china-tensions-intensify/articleshow/137035911.cms", "label": "The Economic Times"},
            {"url": "https://www.msn.com/ja-jp/news/politics/%E9%98%B2%E8%A1%9B%E8%B2%BB-%E9%81%8E%E5%8E%BB%E6%9C%80%E5%A4%A7%EF%BC%91%EF%BC%93%E5%85%86%E5%86%86-%EF%BD%81%EF%BD%89-%E7%84%A1%E4%BA%BA%E6%A9%9F-%E5%8F%8D%E6%92%83%E8%83%BD%E5%8A%9B%E5%BC%B7%E5%8C%96%E3%82%82-%EF%BC%92%EF%BC%97%E5%B9%B4%E5%BA%A6%E4%BA%88%E7%AE%97%E6%A1%88/ar-AA2kiGQn", "label": "Jiji Press (Japanese)"},
        ],
    },
]

NEW_POLICIES = [
    {
        "id": "dot-drone-infrastructure-inspection-grants-fy26",
        "title": "DOT Drone Infrastructure Inspection Grants (FY26)",
        "type": "Incentive Program",
        "level": "Federal",
        "state": "N/A",
        "introduced_date": "2026-12",
        "status": "Active",
        "bill_number": "DOT-HASS-FY26-DIIG",
        "sponsor": "US Department of Transportation",
        "summary": "A $9 million grant round, posted Dec 21, 2026, for state, local and tribal governments to use drones to inspect, maintain and build infrastructure, with awards of $250,000 to $4.5 million. Applications close Feb 19, 2027. The notice bars grants for a covered unmanned aircraft system or to a covered foreign entity for such projects unless an exemption or waiver applies, so Chinese-made drones are out.",
        "full_text_url": "https://www.grants.gov/search-results-detail/363242",
        "robotics_scope": "Drones for infrastructure inspection by public bodies",
        "estimated_budget_usd": 9000000,
        "beneficiaries": ["State and local governments", "Tribal governments"],
        "agency_responsible": ["dot"],
        "startup_eligible": False,
        "application_url": "https://www.grants.gov/search-results-detail/363242",
        "tags": ["federal", "drones", "grant", "covered-uas"],
        "sources": [
            {"url": "https://www.grants.gov/search-results-detail/363242"},
            {"url": "https://apply07.grants.gov/grantsws/rest/opportunity/att/download/355951"},
        ],
        "last_updated": "2026-12-26",
        "themes": ["policy-momentum", "us-supply-chain"],
    },
]

SWEEP_NEWS = [
    {
        "id": "fcc-test-lab-rule-final-2026-12",
        "date": "2026-12-23",
        "title": "FCC's rule ending recognition of test labs in countries without reciprocal agreements goes to the Federal Register",
        "summary": "The order the FCC adopted on Oct 29 was filed for public inspection on Dec 23 and publishes Dec 28 (FR 2026-26331). It limits recognition of test labs, certification bodies and lab accreditation bodies to those in the United States or in economies with a reciprocal agreement, which leaves out labs in China. It takes effect 60 days after publication; affected labs can keep working until Dec 1, 2028, and authorizations granted before then stay valid. It covers any equipment that needs FCC authorization, which includes the radios in drones and connected robots, though the rule does not name them.",
        "category": "Policy",
        "source": "Federal Register (public inspection)",
        "source_type": "Primary",
        "source_url": "https://public-inspection.federalregister.gov/2026-26331.pdf",
        "companies": [],
        "policies": ["fcc-et-24-136-china-test-labs-2026"],
        "themes": ["policy-momentum", "us-supply-chain", "china-scale"],
        "sentiment": "Neutral",
        "confidence": "High",
        "tags": ["fcc", "equipment-authorization", "test-labs", "china"],
        "sources": [
            {"url": "https://public-inspection.federalregister.gov/2026-26331.pdf", "label": "FCC order, FR 2026-26331, public inspection Dec 23"},
            {"url": "https://www.fcc.gov/document/third-ea-integrity-ro", "label": "FCC document page"},
        ],
    },
    {
        "id": "korea-daegu-robot-pact-public-purchase-2026-12",
        "date": "2026-12-23",
        "title": "Korea's industry ministry, Daegu and five firms pledge ₩1.2 trillion for robot plants and parts; government to buy 1,400 robots in 2027",
        "summary": "The trade and industry ministry, Daegu city and five local companies signed an agreement to invest ₩1.2 trillion (about $830 million) in Daegu to add robot production lines and develop core parts. The ministry also said it will start a cross-government purchase of 1,400 robots worth ₩310 billion next year and spend ₩130 billion on trials and purchase subsidies for private firms. The figures are from Korean press accounts of the ministry's announcement.",
        "category": "Policy",
        "source": "Newsworks",
        "source_type": "Secondary",
        "source_url": "https://www.newsworks.co.kr/news/articleView.html?idxno=907897",
        "companies": [],
        "policies": [],
        "themes": ["policy-momentum", "industrial-deployments"],
        "sentiment": "Positive",
        "confidence": "Medium",
        "tags": ["korea", "industrial-policy", "public-procurement", "manufacturing"],
        "sources": [
            {"url": "https://www.newsworks.co.kr/news/articleView.html?idxno=907897", "label": "Newsworks (Korean)"},
        ],
    },
    {
        "id": "nvidia-jetson-iranian-drones-report-2026-12",
        "date": "2026-12-22",
        "title": "NYT: US intelligence found Nvidia Jetson robot computers in Iranian drones; Trump says the chips \"aren't very good\"",
        "summary": "The New York Times reported on Dec 22 that US intelligence found Jetson Orin and Jetson Thor modules, which Nvidia sells to run robots and autonomous machines, inside Iranian-made drones used against US forces this year, after smuggling through third countries. Asked on Dec 24, the President said the chips \"aren't very good because they're not doing much damage\". DroneXL notes that the export-control bill awaiting his signature, S. 6088, is written for data-center chips, not robot modules like Jetson.",
        "category": "Geopolitics",
        "source": "DroneXL, on The New York Times report",
        "source_type": "Secondary",
        "source_url": "https://dronexl.co/2026/12/23/nvidia-jetson-chips-iranian-drones-us-forces/",
        "companies": [],
        "policies": ["s6088-export-controls-modernization-act"],
        "themes": ["defense-procurement", "us-supply-chain"],
        "sentiment": "Negative",
        "confidence": "Medium",
        "tags": ["nvidia", "jetson", "export-controls", "drones", "iran"],
        "sources": [
            {"url": "https://dronexl.co/2026/12/23/nvidia-jetson-chips-iranian-drones-us-forces/", "label": "DroneXL"},
            {"url": "https://www.nytimes.com/2026/12/22/technology/us-chips-iranian-drones.html", "label": "The New York Times (paywalled)"},
            {"url": "https://finance.yahoo.com/technology/ai/articles/not-doing-much-damage-trump-021922448.html", "label": "Yahoo Finance, the President's Dec 24 remarks"},
        ],
    },
    {
        "id": "humanoid-schaeffler-16-hour-trial-2026-12",
        "date": "2026-12-23",
        "title": "UK's Humanoid will start trials at two Schaeffler plants in Germany next month, aiming to show 16-hour working days",
        "summary": "Humanoid is set to start deployments at two Schaeffler sites in Germany in January and, over three to six months, show its robots can work 16 hours a day, Reuters reported. In its own update the London company said it has built 12 of its first-generation Alpha wheeled robots and that the next generation arrives in the first quarter of 2027. The trials follow the Schaeffler deal announced earlier in 2026.",
        "category": "Deployment",
        "source": "Reuters, via MSN",
        "source_type": "Secondary",
        "source_url": "https://www.msn.com/en-us/news/other/europe-bets-on-factory-know-how-in-ai-robot-race-against-us-china/ar-AA2kdI3P",
        "companies": [],
        "policies": [],
        "themes": ["industrial-deployments"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["humanoid", "europe", "automotive-suppliers", "pilot"],
        "sources": [
            {"url": "https://www.msn.com/en-us/news/other/europe-bets-on-factory-know-how-in-ai-robot-race-against-us-china/ar-AA2kdI3P", "label": "Reuters, via MSN"},
            {"url": "https://thehumanoid.ai/one-year-of-alpha-humanoid-shares-the-story-behind-its-first-generation-of-wheeled-robots-in-a-new-video/", "label": "Humanoid, company update"},
        ],
    },
    {
        "id": "inspire-robots-c3-round-2026-12",
        "date": "2026-12-25",
        "title": "Beijing dexterous-hand maker Inspire Robots raises a C3 round of several hundred million yuan, co-led by state funds",
        "summary": "Inspire Robots makes robot hands and micro servo actuators. Its C3 round, co-led by the China Internet Investment Fund and funds managed by CICC Capital, will go to R&D. The company says it can now make more than 50,000 dexterous hands a year and delivered over 10,000 in 2025, and it converted to a joint-stock company in October, a step toward listing. Capacity and delivery figures are the company's.",
        "category": "Funding",
        "source": "IPO Zaozhidao, via QQ News",
        "source_type": "Secondary",
        "source_url": "https://news.qq.com/rain/a/20261225A0ICS000",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "us-supply-chain"],
        "sentiment": "Positive",
        "confidence": "Medium",
        "tags": ["funding", "dexterous-hands", "components", "state-capital", "china"],
        "sources": [
            {"url": "https://news.qq.com/rain/a/20261225A0ICS000", "label": "IPO Zaozhidao (Chinese)"},
            {"url": "https://www.sohu.com/a/1119929693_122054251", "label": "Robot Qianzhan (Chinese)"},
        ],
    },
    {
        "id": "nedo-sakana-physical-ai-models-2026-12",
        "date": "2026-12-25",
        "title": "Japan's NEDO selects Sakana AI to build language and world models from scratch for physical AI",
        "summary": "Under a METI and NEDO programme for post-5G systems, Sakana AI was chosen from five applicants to build an agent language model and a world model for physical AI over fiscal 2026 to 2028, to be tested on machines such as drones and robot arms. The widely reported ¥22 billion is the ceiling NEDO set for the call in fiscal 2026, not the amount awarded to Sakana, which has not been disclosed.",
        "category": "Policy",
        "source": "Sakana AI",
        "source_type": "Primary",
        "source_url": "https://sakana.ai/nedo-sawara/",
        "companies": [],
        "policies": [],
        "themes": ["policy-momentum", "foundation-models", "physical-ai"],
        "sentiment": "Neutral",
        "confidence": "High",
        "tags": ["japan", "nedo", "world-model", "public-funding"],
        "sources": [
            {"url": "https://sakana.ai/nedo-sawara/", "label": "Sakana AI announcement (Japanese)"},
            {"url": "https://thenextweb.com/news/sakana-ai-nedo-self-improving-physical-ai", "label": "The Next Web, on the five applicants and the call's budget"},
        ],
    },
    {
        "id": "ukraine-drone-contracting-2026-12",
        "date": "2026-12-23",
        "title": "Ukraine says it contracted 2.3 times as many unmanned systems in 2026 as in 2025, and five times as many interceptors",
        "summary": "Ukraine's defence ministry said its procurement agency contracted on average more than 2.3 times as many unmanned systems this year as last, covering FPV drones, reusable strike drones, interceptors, long-range attack drones and ground robots. Interceptor contracts rose fivefold and reusable strike drones threefold. The ministry gave ratios rather than unit counts or spending.",
        "category": "Geopolitics",
        "source": "The Defense Post",
        "source_type": "Secondary",
        "source_url": "https://thedefensepost.com/2026/12/23/ukraine-drone-procurement-2026/",
        "companies": [],
        "policies": [],
        "themes": ["defense-procurement"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["ukraine", "drones", "ugv", "procurement", "counter-uas"],
        "sources": [
            {"url": "https://thedefensepost.com/2026/12/23/ukraine-drone-procurement-2026/", "label": "The Defense Post"},
            {"url": "https://dronexl.co/2026/12/23/ukraine-interceptor-drone-contracts-fivefold-2026/", "label": "DroneXL"},
        ],
    },
    {
        "id": "china-jet-engine-curbs-ukraine-ft-2026-12",
        "date": "2026-12-24",
        "title": "FT: China's curbs on small jet engines let Ukrainian drone makers buy only a handful while Russian buyers get large lots",
        "summary": "The Financial Times reported that since China tightened exports of micro jet engines in November, Ukrainian drone makers can buy only small batches, while Russia keeps receiving large quantities. A Ukrainian manufacturer told the paper orders of three to twenty pieces go through but a 1,000-piece order is stopped at customs. China's foreign ministry said it strictly controls dual-use exports. The account rests on Ukrainian makers and officials.",
        "category": "Supply Chain",
        "source": "Meduza, on the Financial Times report",
        "source_type": "Secondary",
        "source_url": "https://meduza.io/en/news/2026/12/24/china-s-jet-engine-curbs-backfire-on-ukraine-financial-times-reports",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "defense-procurement"],
        "sentiment": "Negative",
        "confidence": "Medium",
        "tags": ["export-controls", "china", "drones", "ukraine", "russia", "components"],
        "sources": [
            {"url": "https://meduza.io/en/news/2026/12/24/china-s-jet-engine-curbs-backfire-on-ukraine-financial-times-reports", "label": "Meduza, summarising the FT"},
        ],
    },
    {
        "id": "x-square-xcocobot-service-robot-2026-12",
        "date": "2026-12-22",
        "title": "X Square Robot launches XCOCOBOT, a wheeled two-arm service robot for hotels and care homes run by its WALL-B model",
        "summary": "Shenzhen's X Square Robot released XCOCOBOT, a general-purpose service robot aimed at hotels, care homes, tourist sites and serviced apartments. The company says it plans multi-step tasks from spoken requests, asks a person for help when it fails, runs under 50 decibels and lasts over four hours a charge. No price or delivery date was given.",
        "category": "Competitive",
        "source": "Gasgoo",
        "source_type": "Secondary",
        "source_url": "https://autonews.gasgoo.com/articles/news/x-square-robot-releases-general-purpose-service-robot-xcocobot-natively-equipped-with-wall-b-2135708222677577729",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "foundation-models"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["service-robots", "product-launch", "foundation-model", "china"],
        "sources": [
            {"url": "https://autonews.gasgoo.com/articles/news/x-square-robot-releases-general-purpose-service-robot-xcocobot-natively-equipped-with-wall-b-2135708222677577729", "label": "Gasgoo"},
            {"url": "https://news.qq.com/rain/a/20261223A09C1J00", "label": "Launch report (Chinese)"},
        ],
    },
    {
        "id": "bionit-labs-robot-hands-round-2026-12",
        "date": "2026-12-23",
        "title": "Italy's BionIT Labs raises €6.7 million to sell its prosthetic hand to robot makers",
        "summary": "BionIT Labs, which makes the Adam's Hand prosthesis, raised €6.7 million (about $7.2 million) in an early-stage round to move into robotics and develop its next prosthetics. It is adapting the hand for robot arms and humanoids, a market where most dexterous-hand supply is Chinese.",
        "category": "Funding",
        "source": "SiliconANGLE",
        "source_type": "Secondary",
        "source_url": "https://siliconangle.com/2026/12/23/italian-startup-bionit-raises-7-2m-to-adapt-its-bionic-hands-for-robotics/",
        "companies": [],
        "policies": [],
        "themes": ["us-supply-chain"],
        "sentiment": "Positive",
        "confidence": "Medium",
        "tags": ["funding", "dexterous-hands", "europe", "components"],
        "sources": [
            {"url": "https://siliconangle.com/2026/12/23/italian-startup-bionit-raises-7-2m-to-adapt-its-bionic-hands-for-robotics/", "label": "SiliconANGLE"},
        ],
    },
    {
        "id": "xpeng-yoyo-robotaxi-public-guangzhou-2026-12",
        "date": "2026-12-23",
        "title": "XPeng opens its robotaxi service to the public in parts of Guangzhou, with a safety operator in the driver's seat",
        "summary": "Members of the public can now book XPeng's Level 4 robotaxi through a WeChat mini-program in approved areas of Guangzhou. A safety operator still sits in the driver's seat. XPeng says the service had carried more than 5,000 internal users over 10,000 test rides before opening.",
        "category": "Deployment",
        "source": "China Daily",
        "source_type": "Secondary",
        "source_url": "https://global.chinadaily.com.cn/a/202612/23/WS6b2b6f8fe4b03ebf851a3fe0.html",
        "companies": ["xpeng-robotics"],
        "policies": [],
        "themes": ["china-scale", "industrial-deployments"],
        "sentiment": "Neutral",
        "confidence": "High",
        "tags": ["robotaxi", "autonomous-vehicles", "xpeng", "china"],
        "sources": [
            {"url": "https://global.chinadaily.com.cn/a/202612/23/WS6b2b6f8fe4b03ebf851a3fe0.html", "label": "China Daily"},
            {"url": "https://electriccarsreport.com/2026/12/xpeng-opens-yoyo-level-4-robotaxi-service-to-the-public-in-guangzhou/", "label": "Electric Cars Report, on test-ride figures"},
        ],
    },
]
NEW_NEWS += SWEEP_NEWS

POLICY_UPDATES = {
    "fcc-et-24-136-china-test-labs-2026": {
        "title": "FCC rule: test labs in non-reciprocal economies (ET Docket 24-136)",
        "status": "Introduced",
        "summary": "The FCC adopted the order on October 29, 2026; it was filed for public inspection on December 23 and publishes in the Federal Register on December 28 (2026-26331), taking effect 60 days later. It limits recognition of test labs, certification bodies and lab accreditation bodies to those in the United States or in economies with reciprocal arrangements, with a transition for affected labs ending December 1, 2028; authorizations granted before then stay valid. It reaches the authorization of covered radio-frequency equipment, including the radios in some connected robots and drones, which the rule does not name.",
        "full_text_url": "https://public-inspection.federalregister.gov/2026-26331.pdf",
        "tags": ["federal", "federal-register", "fcc", "china", "testing"],
        "add_source": {"url": "https://public-inspection.federalregister.gov/2026-26331.pdf"},
        "last_updated": "2026-12-26",
    },
}

# Scraped candidates: one rewritten above, the rest dropped (logged in refresh-2026-12-26-dropped.json).
DROP = {
    "hn-51049766", "hn-51049773", "hn-51053277", "hn-51054981",
    "rss-ace-robotics-unveils-xiaoman-x-801", "rss-video-friday-happy-robot-holid-96",
}


def main() -> None:
    news = json.loads(NEWS.read_text())
    news = [r for r in news if not (r["id"] in DROP and r.get("_requires_curator_review"))]
    have = {r["id"] for r in news}
    added = [r for r in NEW_NEWS if r["id"] not in have]
    # Prepend newest first; the archive's own order is left as it is (it is not
    # strictly date-sorted, and re-sorting would rewrite thousands of lines).
    news = sorted(added, key=lambda r: r["date"], reverse=True) + news
    NEWS.write_text(json.dumps(news, indent=2, ensure_ascii=False) + "\n")

    pol = json.loads(POL.read_text())
    phave = {p["id"] for p in pol}
    padd = [p for p in NEW_POLICIES if p["id"] not in phave]
    pol.extend(padd)
    for p in pol:
        upd = POLICY_UPDATES.get(p["id"])
        if not upd:
            continue
        src = upd["add_source"]
        for k, v in upd.items():
            if k != "add_source":
                p[k] = v
        if all(x.get("url") != src["url"] for x in p["sources"]):
            p["sources"].insert(0, src)
    POL.write_text(json.dumps(pol, indent=2, ensure_ascii=False) + "\n")
    print(f"news +{len(added)} (total {len(news)}), policies +{len(padd)}")


if __name__ == "__main__":
    main()


# --- companies (second pass, appended 2026-12-26) ---
COMP = ROOT / "docs/data/companies.json"
NEW_COMPANIES = [
    {
        "id": "inspire-robots",
        "name": "Inspire Robots (因时科技)",
        "founded": "N/A",
        "hq": {"city": "Beijing", "state": "Beijing", "country": "China"},
        "website": "N/A",
        "funding_rounds": [
            {
                "date": "2026-12", "round": "Series C3", "amount_usd": None, "valuation_usd": None,
                "investors": ["China Internet Investment Fund", "CICC Capital"],
                "url": "https://news.qq.com/rain/a/20261225A0ICS000", "confidence": "reported",
                "notes": "Several hundred million yuan, co-led by the China Internet Investment Fund and CICC Capital funds (IPO Zaozhidao, Dec 25).",
                "financing_type": "unspecified",
            }
        ],
        "total_funding_usd": None, "latest_valuation_usd": None,
        "robot_types": ["dexterous hand", "actuator"],
        "primary_use_case": "components",
        "flagship_product": "Dexterous robot hands and micro servo actuators",
        "deployments": [],
        "headcount": None, "headcount_date": None, "target_price_usd": None,
        "open_source": False, "us_manufactured": False, "defense_contracts": False,
        "founders": [], "ceo": "N/A",
        "tags": ["dexterous-hands", "components", "china"],
        "data_confidence": "low",
        "sources": [{"url": "https://news.qq.com/rain/a/20261225A0ICS000"}, {"url": "https://www.sohu.com/a/1119929693_122054251"}],
        "last_updated": "2026-12-26",
        "themes": ["china-scale", "us-supply-chain"],
        "map_category": "enablers",
    },
    {
        "id": "moke-robotics",
        "name": "Moke Robotics (莫刻机器人)",
        "founded": "2026",
        "hq": {"city": "Beijing", "state": "Beijing", "country": "China"},
        "website": "N/A",
        "funding_rounds": [
            {
                "date": "2026-12", "round": "Angel+", "amount_usd": None, "valuation_usd": None,
                "investors": ["Delian Capital", "CDB Capital", "Zhongguancun Science City Fund", "Qianhai Fangzhou", "Binfu Capital", "Alpha Startups", "Monolith"],
                "url": "https://news.qq.com/rain/a/20261225A0CFLG00", "confidence": "reported",
                "notes": "STAR Market Daily: several hundred million yuan. DeepTech gives that as the total of three rounds since April 2026.",
                "financing_type": "unspecified",
            }
        ],
        "total_funding_usd": None, "latest_valuation_usd": None,
        "robot_types": ["foundation model"],
        "primary_use_case": "robot foundation models",
        "flagship_product": "N/A",
        "deployments": [],
        "headcount": None, "headcount_date": None, "target_price_usd": None,
        "open_source": False, "us_manufactured": False, "defense_contracts": False,
        "founders": [], "ceo": "N/A",
        "tags": ["embodied-ai", "foundation-model", "china"],
        "data_confidence": "low",
        "sources": [{"url": "https://news.qq.com/rain/a/20261225A0CFLG00"}, {"url": "https://www.sohu.com/a/1119701726_122014422"}],
        "last_updated": "2026-12-26",
        "themes": ["china-scale", "foundation-models"],
        "map_category": "brains",
    },
    {
        "id": "neros",
        "name": "Neros Technologies",
        "founded": "N/A",
        "hq": {"city": "Torrance", "state": "CA", "country": "USA"},
        "website": "https://neros.tech",
        "funding_rounds": [],
        "total_funding_usd": None, "latest_valuation_usd": None,
        "robot_types": ["drone"],
        "primary_use_case": "defense",
        "flagship_product": "Archer FPV drone; Bandit interceptor",
        "deployments": [
            {
                "customer": "US SOCOM, US Marine Corps, Ukraine", "location": "USA / Ukraine", "robot_count": None,
                "start_date": "2026-12", "status": "reported",
                "use_case": "Company says Bandit counter-drone interceptors are shipping (Dec 23); no quantity or contract named.",
                "source_url": "https://dronexl.co/2026/12/24/neros-bandit-interceptor-shipping-ukraine-socom-marines/",
            }
        ],
        "headcount": None, "headcount_date": None, "target_price_usd": None,
        "open_source": False, "us_manufactured": True, "defense_contracts": True,
        "founders": [], "ceo": "N/A",
        "tags": ["drones", "counter-uas", "defense"],
        "data_confidence": "low",
        "sources": [{"url": "https://dronexl.co/2026/12/24/neros-bandit-interceptor-shipping-ukraine-socom-marines/"}],
        "last_updated": "2026-12-26",
        "themes": ["defense-procurement", "us-supply-chain"],
        "map_category": "defense",
    },
]
LINKS = {
    "inspire-robots-c3-round-2026-12": "inspire-robots",
    "moke-robotics-angel-plus-2026-12": "moke-robotics",
    "neros-bandit-interceptor-shipping-2026-12": "neros",
}


def companies() -> None:
    comp = json.loads(COMP.read_text())
    have = {c["id"] for c in comp}
    add = [c for c in NEW_COMPANIES if c["id"] not in have]
    comp.extend(add)
    COMP.write_text(json.dumps(comp, indent=2, ensure_ascii=False) + "\n")
    news = json.loads(NEWS.read_text())
    for r in news:
        cid = LINKS.get(r["id"])
        if cid and cid not in r["companies"]:
            r["companies"].append(cid)
    NEWS.write_text(json.dumps(news, indent=2, ensure_ascii=False) + "\n")
    print(f"companies +{len(add)}")


if __name__ == "__main__":
    companies()
