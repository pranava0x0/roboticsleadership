"""Curate the 2026-12-30 refresh into news.json, policies.json and companies.json.

Re-runnable: records already present (by id) are skipped. New records are
prepended newest first; the archive's own order is left alone. policies.json
and companies.json are edited by text replacement so the rest of each file
keeps its bytes. Yuan converts at USD/CNY 6.7855.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEWS = ROOT / "docs/data/news.json"
POL = ROOT / "docs/data/policies.json"
COS = ROOT / "docs/data/companies.json"


def rec(id, date, title, summary, category, source, source_type, source_url, themes, tags,
        sources, companies=(), sentiment="Neutral", confidence="High", policies=()):
    return {
        "id": id, "date": date, "title": title, "summary": summary, "category": category,
        "source": source, "source_type": source_type, "source_url": source_url,
        "companies": list(companies), "policies": list(policies), "themes": themes,
        "sentiment": sentiment, "confidence": confidence, "tags": tags,
        "sources": [{"url": u, "label": l} for u, l in sources],
    }


NDRC = "https://www.ndrc.gov.cn/xxgk/zcfb/tz/202612/t20261229_1410918.html"
ONEX = "https://www.1x.tech/discover/1x-2026-update"
PENNDOT = ("https://www.pa.gov/agencies/penndot/news-and-media/newsroom/statewide/2026/"
           "waymo-meets-legal-requirements-under-act-130-to-operate-driverless-vehicles-first-application-approved-in-select-municipalities")
CXMT = "https://www.federalregister.gov/documents/2026/12/29/2026-26493/notice-of-removal-of-designated-chinese-military-company"
FCC_OLD = "https://www.federalregister.gov/public-inspection/2026-26475/promoting-the-integrity-and-security-of-telecommunications-certification-bodies-measurement"
FCC_NEW = "https://www.federalregister.gov/documents/2026/12/29/2026-26475/promoting-the-integrity-and-security-of-telecommunications-certification-bodies-measurement"

# Newest first; within a date, the order is the order the front page should take.
NEW_NEWS = [
    rec(
        "boston-dynamics-capital-increase-2027-2026-12", "2026-12-30",
        "Hyundai is reported to be preparing a share issue of about ₩1 trillion at Boston Dynamics for early 2027",
        "The Korea Economic Daily, citing industry sources, says the money would pay for research and production facilities before Atlas mass production in 2028, and that Hyundai affiliates would most likely buy the new shares. "
        "It would be the first issue since the group and its chairman took full ownership in the third quarter. "
        "The paper puts Boston Dynamics' equity at ₩274.8 billion at the end of September, down from ₩568.0 billion in June. "
        "The board has not voted, and the size and timing depend on that vote.",
        "Funding", "Korea Economic Daily (Korean)", "Secondary",
        "https://www.hankyung.com/article/2026123019101",
        ["industrial-deployments"], ["boston-dynamics", "hyundai", "atlas", "capital-increase", "humanoid"],
        [("https://www.hankyung.com/article/2026123019101", "Korea Economic Daily (Korean)")],
        companies=["boston-dynamics"], confidence="Medium",
    ),
    rec(
        "xiaomi-robotics-2-2026-12", "2026-12-30",
        "Xiaomi says two robots running its new model folded 3,294 boxes in 20 hours at its car plant",
        "Xiaomi published Xiaomi-Robotics-2, one model meant to follow plain-language instructions in places it has not seen. "
        "In 96 trials across 48 open tasks it succeeded 52 times (54.2%); tool use was weakest, at 5 of 18. "
        "The factory run took place at a box-folding station in Xiaomi's EV plant, and the company gave no error rate for it. "
        "Xiaomi plans to open-source the model but has not released the weights. The trial and factory results are its own tests.",
        "Research", "Xiaomi", "Primary",
        "https://robotics.xiaomi.com/xiaomi-robotics-2.html",
        ["china-scale", "foundation-models"], ["xiaomi", "robot-models", "factory", "china"],
        [("https://robotics.xiaomi.com/xiaomi-robotics-2.html", "Xiaomi technical post"),
         ("https://pandaily.com/xiaomi-robotics-2-embodied-model-20-hour-factory-run", "Pandaily")],
    ),
    rec(
        "qianjue-b1-round-2026-12", "2026-12-30",
        "Qianjue Technology, which sells robot control models to other makers, raises a B1 round of several hundred million yuan",
        "Two investors, 宁创投 and 钟山科创基金, joined the round and existing backer InnoAngel added money. "
        "The company says its software has been adapted to more than 50 robot types, among them humanoids, quadrupeds, wheeled robots and arms, and that the money will go to predictive world models and hiring. "
        "It gave no exact amount or valuation.",
        "Funding", "NetEase, via Sina Finance (Chinese)", "Secondary",
        "https://finance.sina.com.cn/stock/t/2026-12-30/doc-inkfwqek9430017.shtml",
        ["china-scale", "foundation-models"], ["funding", "series-b", "embodied-ai", "china"],
        [("https://finance.sina.com.cn/stock/t/2026-12-30/doc-inkfwqek9430017.shtml", "NetEase, via Sina Finance (Chinese)"),
         ("https://news.qq.com/rain/a/20261230A06YNG00", "Guandian New Media, via Tencent News (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "1x-neo-first-deliveries-2026-12", "2026-12-29",
        "1X ships its first NEO home robots to company friends and family; developers come next, in 2027",
        "1X's year-end update says December's first deliveries went to friends and family of the company who hold pre-orders. Developers follow, starting in the Bay Area, then the rest of the reservation list; 1X gave no unit count and no date for ordinary buyers. "
        "It has removed remote operation by a human from the core product and says NEO now runs on its own with its model on board, a claim no outside party has tested. "
        "The company moved its headquarters to San Carlos, California, where a second factory has started production beside the one in Hayward.",
        "Deployment", "1X", "Primary", ONEX,
        ["industrial-deployments", "cost-trajectory"], ["1x", "neo", "home-robot", "humanoid", "deliveries"],
        [(ONEX, "1X 2026 update"),
         ("https://www.1x.tech/discover/neo-factory", "1X on the Hayward factory")],
        companies=["1x-technologies"],
    ),
    rec(
        "china-trade-in-cleaning-robots-2027-2026-12", "2026-12-29",
        "China will subsidise home cleaning robots in 2027: 15% off a robot vacuum or window cleaner, up to RMB 500",
        "The notice from China's planning commission and finance ministry (发改环资〔2026〕1897号) adds household cleaning robots to the national consumer trade-in programme. A buyer gets 15% of the price, up to RMB 500 (about $74), for one of each type. "
        "The 2027 consumer list has three groups: new-energy cars, home safety and cleaning-robot purchases, and gas boilers in the north. "
        "Equipment-renewal money continues for industrial upgrades, but the notice does not name industrial or humanoid robots.",
        "Policy", "National Development and Reform Commission", "Primary", NDRC,
        ["china-scale", "policy-momentum"], ["china", "subsidy", "consumer-robots", "robot-vacuum", "ndrc"],
        [(NDRC, "Notice (Chinese)"),
         ("https://www.ndrc.gov.cn/xxgk/zcfb/tz/202612/P020261229649544948749.pdf", "Attachment with rates and caps (Chinese PDF)"),
         ("https://www.ndrc.gov.cn/xxgk/jd/jd/202612/t20261229_1410922.html", "NDRC questions and answers (Chinese)")],
    ),
    rec(
        "pentagon-delists-cxmt-1260h-2026-12", "2026-12-29",
        "The Pentagon removes memory-chip maker CXMT from its list of Chinese military companies, citing a court ruling won by lidar maker Hesai",
        "The Federal Register notice (91 FR 86986) says the removal complies with an August 18 appeals-court decision in Hesai's case against the Defense Department. The court faulted the department for not letting Hesai contest its own listing; Hesai makes lidar for cars and robots. "
        "The removal is \"without prejudice\", so CXMT can be listed again on other grounds. "
        "The notice covers CXMT only; it does not touch Unitree, RoboSense or Autel, which were added in June.",
        "Policy", "Federal Register", "Primary", CXMT,
        ["policy-momentum", "us-supply-chain"], ["1260h", "cxmt", "hesai", "chips", "china"],
        [(CXMT, "Federal Register notice, 2026-26493"),
         ("https://www.taipeitimes.com/News/biz/archives/2026/12/30/2003870300", "Bloomberg, via Taipei Times")],
    ),
    rec(
        "zeroth-m1-5000-units-2026-12", "2026-12-29",
        "Suzhou's Zeroth says it has built 5,000 of its M1, a 49 cm home robot that sells for RMB 10,999 in China",
        "The company marked the 5,000th M1 at a ceremony on Dec 29. Batch deliveries began in October, and it says units are in kindergartens, elder-care centres and homes. "
        "Its 2,000 square metre plant makes more than 100 a day. "
        "At 49 cm tall and about $1,620, the M1 is a companion robot and does not compare with full-size humanoid shipments. All figures are the company's.",
        "Deployment", "Sina Tech (Chinese)", "Secondary",
        "https://finance.sina.com.cn/jjxw/2026-12-29/doc-inkfvhmh1805894.shtml",
        ["china-scale", "cost-trajectory"], ["zeroth", "home-robot", "humanoid", "china", "production"],
        [("https://finance.sina.com.cn/jjxw/2026-12-29/doc-inkfvhmh1805894.shtml", "Sina Tech (Chinese)"),
         ("https://news.qq.com/rain/a/20261230A0CURN00", "Tencent News, with height and price (Chinese)"),
         ("https://pandaily.com/zeroth-m1-consumer-humanoid-robot-5000-unit-mass-production-delivery", "Pandaily")],
        confidence="Medium",
    ),
    rec(
        "ai2-robotics-alphabrain-2-2026-12", "2026-12-29",
        "Shenzhen's AI² Robotics publishes AlphaBrain 2.0, a robot model with a memory it says reaches back about 2.4 hours",
        "The paper reports 93.2% success on the RoboTwin 2.0 simulation benchmark, 46.8% on RoboDojo and 77.5% on tasks with the company's own AlphaBot 2. "
        "Its 64.7% on RoboCasa365 is below the 69.2% Xiaomi reported a day later on the same benchmark. "
        "The company says it will release the model; the weights were not public on Dec 30. No outside group has repeated the results.",
        "Research", "arXiv", "Primary", "https://arxiv.org/abs/2612.45040",
        ["china-scale", "foundation-models"], ["ai2-robotics", "robot-models", "memory", "simulation", "china"],
        [("https://arxiv.org/abs/2612.45040", "AlphaBrain 2.0 paper"),
         ("https://pandaily.com/ai2-robotics-alphabrain-2-embodied-model-hour-scale-memory", "Pandaily")],
    ),
    rec(
        "xpeng-ceo-humanoid-profit-forecast-2026-12", "2026-12-29",
        "XPeng's chief executive forecasts that humanoids will earn the company more than cars within three to four years",
        "He Xiaopeng told TechCrunch that IRON goes into mass production in January 2027, with business customers first, and that about 75% of XPeng's car technology carries over to the robot. "
        "This is a forecast. In November XPeng dated IRON's release to outside commercial customers to the second quarter of 2027.",
        "Competitive", "TechCrunch", "Secondary",
        "https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/",
        ["china-scale"], ["xpeng", "iron", "humanoid", "forecast", "china"],
        [("https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/", "TechCrunch interview"),
         ("https://finance.sina.com.cn/jjxw/2026-11-25/doc-inizxtsc9542565.shtml", "Securities Times, via Sina Finance, on the November dates (Chinese)")],
        companies=["xpeng-robotics"],
    ),
    rec(
        "schaeffler-solid-state-moby-2026-12", "2026-12-29",
        "Schaeffler will run Noble Machines' Moby humanoid on its own solid-state battery at CES",
        "Schaeffler says the show, Jan 6-9, will be the first time its solid-state cells and pack supply all of a humanoid's operating power. "
        "The announcement gives no runtime, charging time or energy density, so it shows that the pack works in a robot and leaves open whether it beats a lithium-ion one.",
        "Supply Chain", "Robotics & Automation News", "Secondary",
        "https://roboticsandautomationnews.com/2026/12/29/schaeffler-to-demonstrate-solid-state-batteries-powering-noble-machines-moby-humanoid/109432/",
        ["us-supply-chain"], ["schaeffler", "noble-machines", "batteries", "solid-state", "ces"],
        [("https://roboticsandautomationnews.com/2026/12/29/schaeffler-to-demonstrate-solid-state-batteries-powering-noble-machines-moby-humanoid/109432/", "Robotics & Automation News")],
        confidence="Medium",
    ),
    rec(
        "commerce-232-batteries-deadline-extended-2026-12", "2026-12-29",
        "Commerce moves the comment deadline in its battery import investigation from January 6 to January 15",
        "The extension (Federal Register 2026-26454, published Dec 29) came at the request of commenters. The Section 232 investigation covers battery cells, parts, storage systems and battery-management systems. "
        "It names grid storage, electric vehicles and defense uses, and does not say whether batteries built into robots are covered.",
        "Policy", "Federal Register", "Primary", "https://public-inspection.federalregister.gov/2026-26454.pdf",
        ["policy-momentum", "us-supply-chain"], ["section-232", "batteries", "tariffs", "comment-period"],
        [("https://public-inspection.federalregister.gov/2026-26454.pdf", "Extension of comment period, 2026-26454"),
         ("https://public-inspection.federalregister.gov/2026-25552.pdf", "Original notice with the scope, 2026-25552")],
        policies=["bis-232-batteries-comments-2026-12"],
    ),
    rec(
        "pennsylvania-waymo-driverless-2026-12", "2026-12-28",
        "Pennsylvania approves Waymo for driverless operation in parts of the Philadelphia and Pittsburgh areas, the state's first such approval",
        "The state transportation department certified Waymo under Act 130 of 2022 for selected municipalities in Allegheny, Delaware, Montgomery and Philadelphia counties, freeways excluded. "
        "Paid rides still need the Public Utility Commission and, in Philadelphia, the Philadelphia Parking Authority. "
        "The department says the law obliges it to approve any applicant that meets the minimum criteria, and that it will ask legislators for stronger powers.",
        "Policy", "Pennsylvania Department of Transportation", "Primary", PENNDOT,
        ["policy-momentum", "physical-ai"], ["waymo", "robotaxi", "pennsylvania", "autonomous-vehicles"],
        [(PENNDOT, "PennDOT release"),
         ("https://billypenn.com/2026/12/29/waymo-philadelphia-driverless-cars-approval/", "Billy Penn")],
        policies=["pa-act-130-waymo-driverless-2026"],
    ),
    rec(
        "israel-idf-robotics-branch-2026-12", "2026-12-28",
        "Israel's military opens a robotics branch; Israeli media report a goal of about one million drones by the end of 2028",
        "The Robotics, Autonomous Systems and Depth Operations Force now sits beside the ground, air and naval forces. "
        "Israeli outlets also report end-2028 goals of about 10,000 ground robots and 1,000 uncrewed boats. The military's own announcement gives no numbers, and no budget has been published.",
        "Geopolitics", "Trending Topics", "Secondary",
        "https://www.trendingtopics.eu/israel-robot-army-idf-million-drones/",
        ["defense-procurement"], ["israel", "drones", "defense", "ground-robots"],
        [("https://www.trendingtopics.eu/israel-robot-army-idf-million-drones/", "Trending Topics, citing the IDF and Israeli media"),
         ("https://dronexl.co/2026/12/29/idf-robotics-branch-one-million-drones-2028/", "DroneXL")],
        confidence="Medium",
    ),
    rec(
        "china-gallium-fines-japanese-firms-2026-12", "2026-12-23",
        "China fines two Japanese-owned rare-earth companies RMB 519 million (about $76 million) for exporting gallium without licences",
        "China's Commerce Ministry fined Shin-Etsu (Changting) Technology about RMB 445 million and Ganzhou Santoku Rare Earth RMB 73.5 million, ordered both to stop and confiscated the gains. It did not say how much gallium was shipped or where. "
        "Gallium goes into radio-frequency and power chips and has been under Chinese export licensing since August 2023. "
        "The Shin-Etsu unit also makes alloys for rare-earth magnets, the kind used in robot motors, though the fines concern gallium only.",
        "Supply Chain", "Yicai Global", "Secondary",
        "https://www.yicaiglobal.com/news/china-fines-two-japanese-owned-firms-usd74-million-over-unlicensed-gallium-exports",
        ["us-supply-chain", "china-scale"], ["gallium", "export-controls", "critical-minerals", "japan", "china"],
        [("https://www.yicaiglobal.com/news/china-fines-two-japanese-owned-firms-usd74-million-over-unlicensed-gallium-exports", "Yicai Global, on the ministry's notice"),
         ("https://www.messenger-inquirer.com/ap/ap_international_news/china-fines-japanese-companies-over-exports-of-critical-mineral-for-military-technology/article_426ffec1-9986-52d2-9d5e-a3c724b608fb.html", "Associated Press")],
        sentiment="Negative",
    ),
]

PA_WAYMO = {
    "id": "pa-act-130-waymo-driverless-2026",
    "title": "Pennsylvania — Act 130 certification for driverless operation (Waymo)",
    "type": "Regulation",
    "level": "State",
    "state": "PA",
    "introduced_date": "2026-12-28",
    "introduced_date_basis": "certification announced",
    "status": "In effect",
    "status_as_of": "2026-12-30",
    "bill_number": "Act 130 of 2022",
    "sponsor": "Pennsylvania Department of Transportation",
    "summary": "PennDOT certified Waymo on 2026-12-28 to run vehicles without a driver in selected municipalities of Allegheny, Delaware, Montgomery and Philadelphia counties, the first such approval in the state. Freeways are excluded and need a new application. Paid rides need further authorization from the Public Utility Commission and, in Philadelphia, the Philadelphia Parking Authority. Act 130 requires PennDOT to approve an applicant that meets its minimum criteria; the department says it will ask the legislature for stronger oversight powers.",
    "robotics_scope": "Driverless passenger vehicles on local roads.",
    "estimated_budget_usd": None,
    "beneficiaries": [],
    "agency_responsible": [],
    "startup_eligible": False,
    "application_url": None,
    "full_text_url": PENNDOT,
    "quote": "If a company meets the necessary minimum criteria laid out in Act 130, PennDOT must approve their application.",
    "quote_where": "PennDOT press release, 2026-12-28, paragraph 2",
    "sources": [{"url": PENNDOT, "label": "PennDOT press release, December 28, 2026"}],
    "confidence": "High",
    "state_theme": "state-autonomous-vehicles",
    "tags": ["autonomous-vehicles", "robotaxi"],
    "themes": ["policy-momentum", "physical-ai"],
    "last_updated": "2026-12-30",
}


def swap(text: str, old: str, new: str) -> str:
    """Replace old with new once; a second run finds new already in place."""
    if new in text:
        return text
    if text.count(old) != 1:
        raise SystemExit(f"expected exactly one match, found {text.count(old)}: {old[:80]}")
    return text.replace(old, new)


def in_record(text: str, rec_id: str, edits: list) -> str:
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
    later = " Commerce later extended the deadline to January 15, 2027."
    for r in news:
        if r["id"] == "commerce-section-232-batteries-probe-2026-12" and later not in r["summary"]:
            r["summary"] += later
    NEWS.write_text(json.dumps(added + news, indent=2, ensure_ascii=False) + "\n")

    pol = POL.read_text()
    if f'"id": "{PA_WAYMO["id"]}"' not in pol:
        body = "\n".join("  " + l for l in json.dumps(PA_WAYMO, indent=2, ensure_ascii=False).splitlines())
        i = pol.index("[") + 1
        pol = pol[:i] + "\n" + body + "," + pol[i:]
    pol = in_record(pol, "fcc-et-24-136-test-lab-fnprm-2026", [
        ("published in the Federal Register on December 29. It", "published in the Federal Register on December 29 (91 FR 86927). It"),
        ("Comments are due 30 days after publication, January 28, 2027, and replies 60 days after.",
         "Comments are due January 28, 2027, and replies March 1, 2027."),
        ("https://public-inspection.federalregister.gov/2026-26475.pdf", "https://www.govinfo.gov/content/pkg/FR-2026-12-29/pdf/2026-26475.pdf"),
        (FCC_OLD, FCC_NEW),
        ('"last_updated": "2026-12-29"', '"last_updated": "2026-12-30"'),
    ])
    json.loads(pol)
    POL.write_text(pol)

    cos = in_record(COS.read_text(), "1x-technologies", [
        ('"city": "Moss"', '"city": "San Carlos"'),
        ('"state": "N/A"', '"state": "CA"'),
        ('"country": "Norway"', '"country": "USA"'),
        ('"customer": "Consumer pre-orders"', '"customer": "Pre-order holders (company friends and family)"'),
        ('"status": "planned"', '"status": "pilot"'),
        ("NEO household assistance offered by preorder; consumer deliveries planned, not a verified deployment count",
         "First NEO home robots shipped in December 2026 to friends and family of the company; developers follow in 2027, then the rest of the reservation list. No unit count was given"),
        ('"source_url": "https://www.1x.tech/ja_jp/discover/neo-factory"', f'"source_url": "{ONEX}"'),
        ('"us_manufactured": false', '"us_manufactured": true'),
        ("customer deliveries were planned to start in 2026. Capacity", "customer deliveries were planned to start in 2026. In December 2026 it said the first units had shipped to friends and family of the company who held pre-orders, and gave no count. Capacity"),
        ('"last_updated": "2026-10-26"', '"last_updated": "2026-12-30"'),
    ])
    listed = '"sources": [\n      {\n        "url": "https://www.therobotreport.com/1x-announces'
    cos = in_record(cos, "1x-technologies", [(listed, listed.replace('"sources": [\n', f'"sources": [\n      {{\n        "url": "{ONEX}"\n      }},\n'))])
    json.loads(cos)
    COS.write_text(cos)
    print(f"news +{len(added)} (total {len(news) + len(added)})")


if __name__ == "__main__":
    main()
