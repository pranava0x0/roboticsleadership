"""Curate the 2027-01-01 refresh into news.json, policies.json and companies.json.

Re-runnable: records already present (by id) are skipped, new ones are prepended
newest first, and the archive's own order is left alone. policies.json and
companies.json are edited by text replacement so the rest of each file keeps its
bytes. Yuan converts at USD/CNY 6.7855.
"""
import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[2]
NEWS = ROOT / "docs/data/news.json"
POL = ROOT / "docs/data/policies.json"
COS = ROOT / "docs/data/companies.json"


def rec(id: str, date: str, title: str, summary: str, category: str, source: str, source_type: str,
        source_url: str, themes: List[str], tags: List[str], sources: List[Tuple[str, str]],
        companies: Sequence[str] = (), sentiment: str = "Neutral", confidence: str = "High",
        policies: Sequence[str] = ()) -> Dict[str, Any]:
    return {
        "id": id, "date": date, "title": title, "summary": summary, "category": category,
        "source": source, "source_type": source_type, "source_url": source_url,
        "companies": list(companies), "policies": list(policies), "themes": themes,
        "sentiment": sentiment, "confidence": confidence, "tags": tags,
        "sources": [{"url": u, "label": l} for u, l in sources],
    }


AILAW = "http://www.npc.gov.cn/flcaw/flca/ff808181a22bcb4901a2c618964b5329/attachment.pdf"
S257 = "https://www.congress.gov/bill/119th-congress/senate-bill/257/text"
WH7 = "https://www.whitehouse.gov/briefings-statements/2026/12/president-trump-signed-7-congressional-bills-into-law/"
MOFCOM = "https://finance.sina.com.cn/jjxw/2027-01-01/doc-inkhchsi9898418.shtml"
MOFCOM_EN = "https://www.mid-day.com/news/world-news/article/china-condemns-us-law-barring-chinese-vehicles-warns-of-retaliation-23666410"
OPT = "https://x.com/Tesla/status/2138675713834365309"
TESLARATI = "https://www.teslarati.com/tesla-optimus-gen-3-autonomous/"
GIZ = "https://gizmodo.com/teslas-robot-soccer-promo-addresses-criticism-raises-more-questions-2000859302"
IFN = "https://finance.eastmoney.com/a/202701013969832285.html"
YICAI = "https://www.yicaiglobal.com/news/chinas-humanoid-robot-rental-boom-turns-into-price-war-squeezing-new-entrants"
GALBOT = "https://pandaily.com/galbot-rua-robodojo-agent-track-top-success-rate"

DEEP = "https://finance.eastmoney.com/a/202612313969455811.html"
AGILINK = "https://finance.eastmoney.com/a/202612313969477642.html"
DRONEID = "https://finance.eastmoney.com/a/202701013969816519.html"

SYNAPX = "https://finance.eastmoney.com/a/202701013969826670.html"
LINGJING = "https://finance.eastmoney.com/a/202612313969396987.html"
MSCAPE = ("https://autonews.gasgoo.com/articles/news/mscape-raises-hundreds-of-millions-of-yuan-in-pre-a"
          "-and-series-a-funding-2138643585209569281")
REPEN = "https://finance.eastmoney.com/a/202612233962209617.html"
CPUC = "https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-staff-issue-proposal-penalizing-waymo-millions-for-violations"

# Newest first; within a date, the order is the order the front page should take.
NEW_NEWS = [
    rec(
        "mofcom-countermeasures-connected-vehicle-law-2027-01", "2027-01-01",
        "China's commerce ministry says it will announce countermeasures to the U.S. ban on Chinese cars",
        "The ministry said on January 1 that the Connected Vehicle Security Act breaks World Trade Organization rules and that China \"will announce countermeasures in due course\". It gave no measures and no date. "
        "The White House has confirmed that the President signed the law on Dec 30. "
        "Its October 2025 rare-earth export rules, which cover inputs to robot motors, are paused until January 10; a December truce extension would move that to July 10 once both sides publish notices.",
        "Policy", "Ministry of Commerce, via Sina Finance (Chinese)", "Primary", MOFCOM,
        ["policy-momentum", "china-scale"], ["connected-vehicles", "countermeasures", "trade", "china"],
        [(MOFCOM, "Ministry of Commerce statement, via Sina Finance (Chinese)"),
         (WH7, "White House list of bills signed Dec 30"),
         (MOFCOM_EN, "Mid-Day")],
        policies=["hr8730-connected-vehicle-security-act"],
    ),
    rec(
        "china-embodied-ai-funding-2026-total-2027-01", "2027-01-01",
        "Chinese embodied-AI companies announced 615 funding rounds in 2026, and the money fell by a quarter in the second half",
        "The disclosed amounts add up to RMB 157.6 billion (about $23.2 billion) from January 4 to December 29, by International Finance News's count of IT Juzi data. "
        "First-half rounds raised RMB 90.4 billion and second-half rounds RMB 67.1 billion, a 25.8% drop, while the number of rounds rose from 300 to 315. "
        "The newspaper calls its count incomplete. A separate Yicai tally found at least 29 Chinese robot companies that went bankrupt, dissolved or stopped operating between January 2025 and November 2026.",
        "Funding", "International Finance News, via Eastmoney (Chinese)", "Secondary", IFN,
        ["china-scale"], ["funding", "it-juzi", "embodied-ai", "china"],
        [(IFN, "International Finance News, via Eastmoney (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "china-drone-id-code-standard-2027-01", "2027-01-01",
        "China starts requiring a 20-character ID code on every civil drone",
        "The mandatory national standard took effect on January 1. Civil drones made, sold or used in China must be registered in a national product system, and drones built by hobbyists get their own code format. "
        "The standard also sets how a drone reports and broadcasts its code in flight. A separate, voluntary code for robots starts February 1.",
        "Policy", "Cailian, via Eastmoney (Chinese)", "Secondary", DRONEID,
        ["china-scale", "policy-momentum"], ["drones", "identification", "standards", "china"],
        [(DRONEID, "Cailian, via Eastmoney (Chinese)"),
         ("https://finance.eastmoney.com/a/202701013969845926.html", "Beijing News, via Eastmoney (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "synapx-tendon-hand-pilot-line-2027-01", "2027-01-01",
        "China's SynapX opens a pilot line for tendon-driven robot hands and aims for capacity of about 20,000 a year in 2027",
        "The line in Beijing's Haidian district is planned for several hundred hands a month, and the company began shipping in December, Jiemian reports. "
        "The 20,000 figure is a target for a larger factory it wants running by June, according to a person Jiemian did not name.",
        "Supply Chain", "Jiemian, via Eastmoney (Chinese)", "Secondary", SYNAPX,
        ["china-scale"], ["synapx", "dexterous-hands", "production", "components", "china"],
        [(SYNAPX, "Jiemian, via Eastmoney (Chinese)")],
        confidence="Low",
    ),
    rec(
        "galbot-rua-robodojo-agent-track-2027-01", "2027-01-01",
        "Galbot reports 95.65% success on a simulated robot-arm benchmark where the next entry scored 82.81%",
        "Galbot-RUA is an agent that drives a robot with camera images and joint readings, and the score is for the Agent Track of RoboDojo, 34 simulated tasks. "
        "A faster mode cut the median task from 1,050.8 to 377.0 seconds, and average success fell to 90.8%. "
        "All the figures are Galbot's. It gave no results on real robots.",
        "Research", "Pandaily", "Secondary", GALBOT,
        ["china-scale", "foundation-models"], ["galbot", "robodojo", "benchmark", "robot-agents", "china"],
        [(GALBOT, "Pandaily, citing Galbot")],
        companies=["galbot"],
        confidence="Medium",
    ),
    rec(
        "tesla-optimus-gen-3-video-2026-12", "2026-12-31",
        "Tesla shows Optimus Gen 3 playing soccer and carrying a couch, and says no one was controlling the robots",
        "In the 2-minute-38-second video the robots also sort groceries into bins, and one picks an object off the floor on its second try. "
        "Tesla says they run on their own cameras and computers. No outside group has checked that, and earlier Optimus demonstrations appeared to use remote operators. "
        "An on-screen note says the robot is not for sale. Tesla gave no price, production count or results from factory work.",
        "Competitive", "Tesla, on X", "Primary", OPT,
        ["physical-ai", "industrial-deployments"], ["tesla", "optimus", "humanoid", "demo"],
        [(OPT, "Tesla on X"), (TESLARATI, "Teslarati, on the video and its disclaimer"),
         (GIZ, "Gizmodo, on the earlier remote-operated demonstrations")],
        companies=["tesla-optimus"],
    ),
    rec(
        "china-draft-ai-law-text-robot-duties-2026-12", "2026-12-31",
        "China publishes its draft AI law, with safety duties for machines that act on their own in public places, homes and workplaces",
        "Article 47 never uses the word \"robot\". It covers providers of AI agents that can act \"in the physical environment with a high degree of autonomy\". "
        "They would have to meet rules on operating areas and emergencies in public, protect people's safety and dignity at home, and set up monitoring and traceable responsibility at work. "
        "Fines would run up to RMB 10 million (about $1.5 million) in the gravest cases. "
        "Article 71 lets the government retaliate against foreign limits on Chinese AI that it considers discriminatory and in breach of international law. Comments close January 29. The English here is this site's translation.",
        "Policy", "National People's Congress (Chinese)", "Primary", AILAW,
        ["china-scale", "policy-momentum"], ["ai-law", "npc", "robot-safety", "governance", "china"],
        [(AILAW, "Draft AI law, National People's Congress (PDF, Chinese)"),
         ("http://www.npc.gov.cn/flcaw/", "NPC list of drafts open for comment (Chinese)"),
         ("https://china.caixin.com/2027-01-01/102521315.html", "Caixin (Chinese)")],
    ),
    rec(
        "china-humanoid-rental-losses-2026-12", "2026-12-31",
        "Renting out a Unitree G1 humanoid in China now brings as little as RMB 300 a day, and one newer rental firm says it loses money",
        "That is about $44, without an engineer. A manager at one rental firm told Yicai that daily rates have fallen from a peak of RMB 20,000 to just over RMB 1,000. "
        "The firm bought dozens of robots last spring and says it loses money every month. "
        "Most rentals are for shows. Counterpoint Research says 13% of shipments worldwide in the first half of 2026 went to manufacturers and 5% to warehousing and logistics.",
        "Deployment", "Yicai Global", "Secondary", YICAI,
        ["china-scale", "cost-trajectory"], ["rental", "humanoid", "unitree", "pricing", "china"],
        [(YICAI, "Yicai Global")],
        companies=["unitree"], sentiment="Negative", confidence="Medium",
    ),
    rec(
        "deep-robotics-star-filing-humanoid-sales-2026-12", "2026-12-31",
        "DEEP Robotics' share-sale filing shows it sold six humanoids in the first half of 2026; robot dogs still bring in most of its revenue",
        "The Hangzhou company wants to raise about RMB 2.5 billion (about $368 million) on Shanghai's STAR Market. "
        "Humanoids were 1.08% of first-half revenue and its Jueying robot dogs 53.21%. "
        "The average price of its larger dog fell from RMB 357,300 in 2023 to RMB 228,200. "
        "It plans yearly capacity for 38,800 robot dogs, 15,000 wheeled-leg robots and 3,000 humanoids, and the exchange has asked how it will sell them.",
        "Funding", "China Business Journal, via Eastmoney (Chinese)", "Secondary", DEEP,
        ["china-scale", "cost-trajectory"], ["ipo", "deep-robotics", "quadruped", "humanoid", "china"],
        [(DEEP, "China Business Journal, citing the prospectus (Chinese)")],
        companies=["deep-robotics"], confidence="Medium",
    ),
    rec(
        "agilink-20000-omnihand-2026-12", "2026-12-31",
        "Chinese robot-hand maker AgiLink says it has built 20,000 hands and now uses one on the line that makes them",
        "The count is of OmniHand units produced at a plant in Shaoxing, not units sold, and AgiLink did not say over what period. "
        "The company says the hand fastens screws at a test station. The figures are its own.",
        "Supply Chain", "Jiemian, via Eastmoney (Chinese)", "Secondary", AGILINK,
        ["china-scale", "us-supply-chain"], ["agilink", "dexterous-hands", "production", "components", "china"],
        [(AGILINK, "Jiemian, via Eastmoney (Chinese)"),
         ("https://finance.eastmoney.com/a/202612313969528997.html", "Guandian, via Eastmoney (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "s257-resilient-supply-chains-act-signed-2026-12", "2026-12-30",
        "A new U.S. supply-chain law names robotics as an emerging technology and gives Commerce until late April to list critical goods",
        "The President signed the Promoting Resilient Supply Chains Act (S. 257) on Dec 30. "
        "Commerce has 120 days to set up a working group and to designate critical industries, supply chains and goods, with a public comment period. "
        "A good can qualify if going without it would badly harm U.S. national or economic security and either critical infrastructure or an emerging technology. The law's list of emerging technologies includes robotics, automated vehicles and AI. "
        "A national strategy is due within 18 months. The law authorizes no new money.",
        "Policy", "Congress.gov (enrolled text)", "Primary", S257,
        ["policy-momentum", "us-supply-chain"], ["supply-chain", "commerce", "critical-goods", "federal"],
        [(S257, "Enrolled text of S. 257"), (WH7, "White House list of bills signed Dec 30")],
        policies=["s257-promoting-resilient-supply-chains-act"],
    ),
    rec(
        "mscape-pre-a-a-rounds-2026-12", "2026-12-30",
        "Robot-computer maker MScape raises several hundred million yuan over two rounds to design its own chip",
        "State-backed SDIC Xiandao led the Pre-A round and Guofu Rongtong led the A. MScape, called Lingjing Zhiyuan in Chinese, gave no amount for either round and no valuation. "
        "It makes the onboard computer and operating system for robots, and will use the money for a robot chip and for sales abroad, run from Singapore.",
        "Funding", "Securities Times, via Eastmoney (Chinese)", "Secondary", LINGJING,
        ["china-scale", "foundation-models"], ["funding", "chips", "compute", "china"],
        [(LINGJING, "Securities Times, via Eastmoney (Chinese)"), (MSCAPE, "Gasgoo")],
        confidence="Medium",
    ),
    rec(
        "miit-rare-earth-penalty-benchmarks-2026-12", "2026-12-23",
        "China's industry ministry sets out how it will calculate fines under its rare-earth rules",
        "The table took effect when it was published. Brokerage China Securities says it is the first to give calculable penalties for six kinds of violation of the Rare Earth Management Regulations. "
        "Rare earths go into the magnets in most robot joint motors.",
        "Supply Chain", "Jiemian, via Eastmoney (Chinese)", "Secondary", REPEN,
        ["us-supply-chain", "china-scale"], ["rare-earths", "magnets", "enforcement", "china"],
        [(REPEN, "Jiemian, citing the industry ministry (Chinese)"),
         ("https://finance.eastmoney.com/a/202612313968702015.html", "China Securities note, via Eastmoney (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "cpuc-staff-waymo-minors-penalty-2026-12", "2026-12-22",
        "California regulators' staff propose a $2.5 million penalty on Waymo for carrying minors without an adult",
        "The proposed order covers trips between August 2023 and July 2025. California bars driverless services from carrying anyone under 18 without an adult. "
        "Waymo has 30 days to accept or ask for a hearing, and the commissioners could vote on February 4. "
        "A separate proceeding is considering whether to allow such rides.",
        "Policy", "California Public Utilities Commission", "Primary", CPUC,
        ["policy-momentum"], ["waymo", "robotaxi", "california", "enforcement"],
        [(CPUC, "CPUC announcement, Dec 22"),
         ("https://www.mercurynews.com/2026/12/24/regional-2-5-million-fine-proposed-for-waymo-regarding-minors-riding-alone/", "Mercury News")],
        policies=["ca-cpuc-av-passenger-programs"],
    ),
]

S257_POLICY: Dict[str, Any] = {
    "id": "s257-promoting-resilient-supply-chains-act",
    "title": "Promoting Resilient Supply Chains Act of 2025",
    "type": "Bill",
    "level": "Federal",
    "state": "N/A",
    "introduced_date": "2025-01-27",
    "status": "Signed",
    "bill_number": "S. 257",
    "sponsor": "Sen. Maria Cantwell (D-WA)",
    "summary": "Puts the Assistant Secretary of Commerce for Industry and Analysis in charge of mapping critical supply chains and reducing reliance on countries that pose a national-security risk (Sec. 2). Within 120 days of signing, about April 29, 2027, Commerce must set up a Supply Chain Resilience Working Group and designate critical industries, supply chains and goods, with a period of public comment (Sec. 3). A first report to Congress is due within a year and a national strategy within 18 months. No new funds are authorized (Sec. 5), and the law ends after 10 years (Sec. 6). The Senate passed it on June 26, 2025, the House on Dec 9, 2026, and the President signed it on Dec 30, 2026.",
    "robotics_scope": "Section 7 lists robotics among the emerging technologies, beside AI, automated vehicles, unmanned delivery systems and advanced manufacturing. A \"critical good\" is one whose absence would have a debilitating impact on national or economic security and on critical infrastructure or an emerging technology, so robot parts such as magnets or actuators could be designated. None has been yet.",
    "full_text_url": S257,
    "estimated_budget_usd": None,
    "beneficiaries": [],
    "agency_responsible": ["doc"],
    "startup_eligible": False,
    "application_url": None,
    "tags": ["federal", "supply-chain", "manufacturing"],
    "themes": ["us-supply-chain", "policy-momentum"],
    "sources": [
        {"url": S257, "label": "Enrolled text, Congress.gov"},
        {"url": "https://www.congress.gov/bill/119th-congress/senate-bill/257/all-actions", "label": "Congress.gov actions"},
        {"url": WH7, "label": "White House list of bills signed Dec 30"},
    ],
    "last_updated": "2027-01-01",
}


def swap(text: str, old: str, new: str) -> str:
    """Replace old with new once; a second run finds new already in place."""
    if new in text:
        return text
    if text.count(old) != 1:
        raise SystemExit(f"expected exactly one match, found {text.count(old)}: {old[:80]}")
    return text.replace(old, new)


def in_record(text: str, rec_id: str, edits: List[Tuple[str, str]]) -> str:
    """Apply swaps only inside the record with this id."""
    i = text.index(f'\n    "id": "{rec_id}"')
    end = text.find("\n  },", i)
    end = len(text) if end < 0 else end
    body = text[i:end]
    for old, new in edits:
        body = swap(body, old, new)
    return text[:i] + body + text[end:]


def main() -> None:
    news = json.loads(NEWS.read_text())
    have = {r["id"] for r in news}
    added = [r for r in NEW_NEWS if r["id"] not in have]
    NEWS.write_text(json.dumps(added + news, indent=2, ensure_ascii=False) + "\n")

    pol = POL.read_text()
    if f'"id": "{S257_POLICY["id"]}"' not in pol:
        block = json.dumps(S257_POLICY, indent=2, ensure_ascii=False).replace("\n", "\n  ")
        pol = pol.replace("[\n", "[\n  " + block + ",\n", 1)
    pol = in_record(pol, "hr8730-connected-vehicle-security-act", [
        ("The President signed it on Dec 30, according to Reuters and Bloomberg.", "The President signed it on Dec 30."),
        ('"url": "https://landline.media/', f'"url": "{WH7}"\n      }},\n      {{\n        "url": "https://landline.media/'),
        ('"last_updated": "2026-12-31"', '"last_updated": "2027-01-01"'),
    ])
    json.loads(pol)
    POL.write_text(pol)

    cos = in_record(COS.read_text(), "tesla-optimus", [
        ("Optimus V3 (production ramp; V3 is not the version planned for commercial sale)",
         "Optimus Gen 3, also called V3 (production ramp; not the version planned for commercial sale)"),
        ('"last_updated": "2026-11-11"', '"last_updated": "2027-01-01"'),
    ])
    cos = in_record(cos, "deep-robotics", [
        ('"last_updated": "2026-06-12"', '"last_updated": "2027-01-01"'),
        ('"wheeled-legged robot"', '"wheeled-legged robot",\n      "humanoid"'),
        ('"sources": [\n', f'"sources": [\n      "{DEEP}",\n'),
    ])
    json.loads(cos)
    COS.write_text(cos)
    logging.info("news +%d (total %d)", len(added), len(news) + len(added))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()
