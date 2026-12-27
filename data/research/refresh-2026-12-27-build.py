"""Curate the 2026-12-27 refresh into news.json / policies.json / supply_chain.json.

Re-runnable: records already present (by id) are skipped; scraped candidates
listed in DROP are removed only if still flagged for review. New records are
prepended newest first; the archive's own order is left alone.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEWS = ROOT / "docs/data/news.json"
POL = ROOT / "docs/data/policies.json"
SC = ROOT / "docs/data/supply_chain.json"

NEW_NEWS = [
    {
        "id": "miit-2027-work-plan-humanoid-open-call-2026-12",
        "date": "2026-12-26",
        "title": "China's industry ministry puts \"open call\" innovation tasks for humanoid robots and embodied AI on its 2027 work list",
        "summary": "At its national work conference on Dec 25-26, MIIT set ten tasks for 2027. Under the fifth, industrial upgrading, it will run \"揭榜挂帅\" open-call innovation tasks, in which firms bid to solve problems the state lists, in humanoid robots and embodied AI, alongside biomanufacturing, hydrogen equipment and atomic-level manufacturing. The same list includes building ultra-large computing clusters. The readout gives no budget, target or deadline for the robot tasks; a call notice would set those.",
        "category": "Policy",
        "source": "MIIT work conference readout, via Sohu",
        "source_type": "Primary",
        "source_url": "https://www.sohu.com/a/1120255964_122662607",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "policy-momentum"],
        "sentiment": "Neutral",
        "confidence": "High",
        "tags": ["miit", "industrial-policy", "humanoid", "embodied-ai", "china"],
        "sources": [
            {"url": "https://www.sohu.com/a/1120255964_122662607", "label": "MIIT conference readout, reposted (Chinese)"},
            {"url": "https://finance.sina.cn/2026-12-26/detail-inkfnrfz6307601.d.html?vt=4", "label": "Sina Finance (Chinese)"},
        ],
    },
    {
        "id": "china-ai-law-npc-robot-liability-commentary-2026-12",
        "date": "2026-12-26",
        "title": "A Party School paper calls for risk tiers, maker liability and recalls for robots as China's legislature prepares to read a draft AI law",
        "summary": "In Study Times, Fudan University vice-president Jiang Yugang wrote that safety testing for embodied AI lags the robots being deployed, and proposed classing robots by setting, closeness to people and autonomy, with stricter entry rules for high-risk uses, defined duties for makers, algorithm developers and operators, and accident reporting and recalls. \"There is no 'undo' button in the physical world,\" he wrote. It is a commentary, not policy. Separately, Xinhua reported on Dec 21 that the NPC Standing Committee will deliberate a draft AI law at its Dec 28-31 session; its text has not been published.",
        "category": "Policy",
        "source": "South China Morning Post, via The Star",
        "source_type": "Secondary",
        "source_url": "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/26/china-needs-legal-framework-for-robots-embodied-ai-party-journal-says",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "policy-momentum"],
        "sentiment": "Neutral",
        "confidence": "High",
        "tags": ["ai-law", "liability", "safety", "embodied-ai", "npc", "china"],
        "sources": [
            {"url": "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/26/china-needs-legal-framework-for-robots-embodied-ai-party-journal-says", "label": "SCMP via The Star, Dec 26"},
            {"url": "http://www.chinaview.cn/20261221/acb438e2c88c4518bd8dfa6bb9ae1e1a/c.html", "label": "Xinhua, Dec 21: session agenda"},
        ],
    },
    {
        "id": "ccid-2027-outlook-humanoid-output-exports-2026-12",
        "date": "2026-12-26",
        "title": "A ministry think tank says China made over 40,000 humanoids in the first half and exported nearly 17,000 \"intelligent bionic robots\" in nine months",
        "summary": "The China Center for Information Industry Development (CCID), under MIIT, released a 2027 outlook for embodied AI, summarised by CCTV News. It says China had more than 400 humanoid models and made more than 40,000 humanoids in the first half of 2026, forecasts more than 100,000 for the year, and puts Chinese firms above 90% of global humanoid shipments, without a stated method. Exports of intelligent bionic robots in the first nine months were nearly 17,000 units worth RMB 1.417 billion (about $209 million). CCID's report expects humanoids to reach a commercial boom after 2030.",
        "category": "Supply Chain",
        "source": "CCTV News, via Sina Finance",
        "source_type": "Secondary",
        "source_url": "https://finance.sina.com.cn/jjxw/2026-12-26/doc-inkfmtzu0473695.shtml",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "cost-trajectory"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["ccid", "humanoid", "output", "exports", "statistics", "china"],
        "sources": [
            {"url": "https://finance.sina.com.cn/jjxw/2026-12-26/doc-inkfmtzu0473695.shtml", "label": "CCTV News via Sina Finance (Chinese)"},
            {"url": "https://finance.sina.com.cn/tech/digi/2026-12-26/doc-inkfmuam6576803.shtml", "label": "IT Home via Sina Tech (Chinese)"},
        ],
    },
    {
        "id": "taiwan-bars-chinese-drone-parts-procurement-2026-12",
        "date": "2026-12-26",
        "title": "Taiwan will bar Chinese drones and drone parts from all government purchases, with a one-year grace for screws, lenses and passive parts",
        "summary": "Taiwan's Public Construction Commission has removed the exemptions in its drone procurement rules for special missions or a lack of local models, so Chinese-made components are no longer allowed. Chip packaging and testing must be done outside China, Hong Kong and Macau, and suppliers must submit hardware and software bills of materials. Passive components, screws, carbon-fibre tubes, plain optical lenses and magnets without chips get a grace year: the stricter rule applies to contracts awarded from January 1, 2028. Taiwan's drone exports reached a record NT$10.21 billion (about $309 million) from January to October.",
        "category": "Geopolitics",
        "source": "Taipei Times",
        "source_type": "Secondary",
        "source_url": "https://www.taipeitimes.com/News/front/archives/2026/12/26/2003870111",
        "companies": [],
        "policies": [],
        "themes": ["us-supply-chain", "defense-procurement"],
        "sentiment": "Neutral",
        "confidence": "High",
        "tags": ["taiwan", "drones", "procurement", "supply-chain", "china"],
        "sources": [
            {"url": "https://www.taipeitimes.com/News/front/archives/2026/12/26/2003870111", "label": "Taipei Times, Dec 26"},
        ],
    },
    {
        "id": "ubtech-5000th-industrial-humanoid-2026-12",
        "date": "2026-12-26",
        "title": "UBTech says it has built 5,000 industrial humanoids, counting wheeled Cruzr models as well as Walker S robots",
        "summary": "UBTech marked its 5,000th industrial humanoid, a Walker S3, at a ceremony that Sina Finance dates to Dec 26. The company says the 5,000 cover the Walker S series, Cruzr S2 and Cruzr Y1, so not all are legged, and the figure is units built, not units delivered or paid for. The count is the company's.",
        "category": "Deployment",
        "source": "Sina Finance (Hong Kong stocks)",
        "source_type": "Secondary",
        "source_url": "https://finance.sina.com.cn/stock/hkstock/hkstocknews/2026-12-27/doc-inkfqcim0750191.shtml",
        "companies": ["ubtech"],
        "policies": [],
        "themes": ["china-scale", "industrial-deployments"],
        "sentiment": "Positive",
        "confidence": "Medium",
        "tags": ["ubtech", "humanoid", "production", "milestone", "china"],
        "sources": [
            {"url": "https://finance.sina.com.cn/stock/hkstock/hkstocknews/2026-12-27/doc-inkfqcim0750191.shtml", "label": "Sina Finance (Chinese)"},
            {"url": "https://www.itbear.com.cn/html/2026-12/1645265.html", "label": "ITBear (Chinese)"},
        ],
    },
    {
        "id": "kawasaki-ceo-humanoids-mass-production-ft-2026-12",
        "date": "2026-12-26",
        "title": "Kawasaki Heavy's chief executive tells the FT that humanoids are \"almost meaningless\" for mass production",
        "summary": "Yasuhiko Hashimoto, whose company built Japan's first domestic industrial robot in 1969, told the Financial Times that machines built for one task will beat a general-purpose body on a production line, and that dancing demonstrations lead people to overrate humanoids. He said Chinese developers have become technically strong with far more money and engineers. Kawasaki still develops its own Kaleido humanoid and, per the interview, sees interest from chipmakers and carmakers for maintenance work rather than line work.",
        "category": "Competitive",
        "source": "Financial Times",
        "source_type": "Secondary",
        "source_url": "https://www.ft.com/content/b60effa4-4885-4f2b-856d-54e16a80b160",
        "companies": [],
        "policies": [],
        "themes": ["industrial-deployments", "cost-trajectory"],
        "sentiment": "Negative",
        "confidence": "Medium",
        "tags": ["kawasaki", "humanoid", "manufacturing", "japan", "discourse"],
        "sources": [
            {"url": "https://www.ft.com/content/b60effa4-4885-4f2b-856d-54e16a80b160", "label": "Financial Times interview, Dec 26 (paywall)"},
            {"url": "https://startupfortune.com/kawasaki-ceo-calls-humanoid-robots-almost-meaningless-for-mass-production/", "label": "Startup Fortune summary, Dec 27"},
        ],
    },
    {
        "id": "xpeng-brian-gu-shares-robotics-unit-2026-12",
        "date": "2026-12-25",
        "title": "XPeng's vice chairman sells 2 million shares, about HK$79 million; an XPeng executive says the money buys new shares in its humanoid unit",
        "summary": "Brian Gu sold 2 million XPeng shares in Hong Kong on Dec 21 for about HK$79.3 million (about $10 million) and disclosed the sale to the SEC on Dec 23. XPeng vice president Yu Tao said on Dec 25 that the money goes to new shares in the robotics business, which is raising $900 million at a $6.3 billion post-money valuation; Caixin reports Gu pledged $20 million to that round in August.",
        "category": "Funding",
        "source": "Caixin",
        "source_type": "Secondary",
        "source_url": "https://companies.caixin.com/2026-12-25/102519105.html",
        "companies": ["xpeng-robotics"],
        "policies": [],
        "themes": ["china-scale"],
        "sentiment": "Neutral",
        "confidence": "High",
        "tags": ["xpeng", "humanoid", "funding", "insider", "china"],
        "sources": [
            {"url": "https://companies.caixin.com/2026-12-25/102519105.html", "label": "Caixin (Chinese)"},
            {"url": "https://auto.ifeng.com/c/8z9Perp4aAL", "label": "Wangtongshe via ifeng (Chinese)"},
        ],
    },
    {
        "id": "dexmal-dexloop-open-source-2026-12",
        "date": "2026-12-25",
        "title": "Beijing's Dexmal describes DexLoop, a system it says keeps retraining robot policies from fleet data while the robots work",
        "summary": "Dexmal posted a DexLoop project site on GitHub on Dec 16, with result data and a report but no training code; Sohu reported on Dec 25 that the company had open-sourced it. Dexmal says DexLoop runs reinforcement learning on real robots asynchronously between the robots and the cloud, with people taking over to correct mistakes. Dexmal says it has more than 200 robots deployed at three sites, an average autonomous success rate of 93.1% on 16 tasks, and turnaround for a single task cut from 10-30 hours or more to four; the figures are the company's.",
        "category": "Research",
        "source": "Sohu",
        "source_type": "Secondary",
        "source_url": "https://www.sohu.com/a/1119843480_122502583",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "foundation-models"],
        "sentiment": "Neutral",
        "confidence": "Medium",
        "tags": ["dexmal", "reinforcement-learning", "fleet-learning", "china"],
        "sources": [
            {"url": "https://www.sohu.com/a/1119843480_122502583", "label": "Sohu (Chinese)"},
            {"url": "https://github.com/dexmal/dexloop", "label": "DexLoop repository"},
        ],
    },
    {
        "id": "yutong-heavy-driverless-mine-trucks-yunnan-2026-12",
        "date": "2026-12-24",
        "title": "Yutong Heavy hands 20 battery-electric driverless mine trucks to a Yunnan phosphate mine",
        "summary": "Yutong Heavy Industries delivered 20 driverless electric trucks to Yunnan Phosphate Chemical Group's Jinning mine on Dec 24. The company says they position, load, haul, unload and avoid obstacles on their own under fleet dispatch, and calls it Yunnan's first driverless mine-truck project and the first 20-truck mixed fleet at an open-pit mine in south-west China.",
        "category": "Deployment",
        "source": "Securities Daily, via Sina Finance",
        "source_type": "Secondary",
        "source_url": "https://finance.sina.com.cn/jjxw/2026-12-25/doc-inkfirci6500080.shtml",
        "companies": [],
        "policies": [],
        "themes": ["china-scale", "industrial-deployments"],
        "sentiment": "Positive",
        "confidence": "High",
        "tags": ["autonomous-trucks", "mining", "yutong", "china"],
        "sources": [
            {"url": "https://finance.sina.com.cn/jjxw/2026-12-25/doc-inkfirci6500080.shtml", "label": "Securities Daily via Sina (Chinese)"},
            {"url": "https://finance.stockstar.com/IG2026122500019349.shtml", "label": "Stockstar (Chinese)"},
        ],
    },
]

# S. 6088: status line only; the row's history stays.
POLICY_TEXT = {
    "s6088-export-controls-modernization-act": (
        "It was presented to him on Dec 21 and was unsigned as of the morning of Dec 25.",
        "It was presented to him on Dec 21; Congress.gov still listed that as the latest action on Dec 27.",
    ),
}

# supply-chain KPI: a counted half-year figure replaces a growth forecast.
SC_TEXT = (
    '{ "label": "China humanoid output", "value": "Up to +94%", "sub": "TrendForce 2026 growth forecast, not realized output", "sources": ["https://www.trendforce.com/presscenter/news/20260409-13007.html"] },',
    '{ "label": "China humanoid output, H1 2026", "value": "40K+", "sub": "CCID count; full-year forecast above 100,000", "sources": ["https://finance.sina.com.cn/jjxw/2026-12-26/doc-inkfmtzu0473695.shtml"] },',
)

DROP = {"hn-51061103", "hn-51062935", "rss-engineai-says-its-robots-can-r-661"}


def main() -> None:
    news = json.loads(NEWS.read_text())
    news = [r for r in news if not (r["id"] in DROP and r.get("_requires_curator_review"))]
    have = {r["id"] for r in news}
    added = [r for r in NEW_NEWS if r["id"] not in have]
    news = sorted(added, key=lambda r: r["date"], reverse=True) + news
    NEWS.write_text(json.dumps(news, indent=2, ensure_ascii=False) + "\n")

    pol = POL.read_text()
    for old, new in POLICY_TEXT.values():
        pol = pol.replace(old, new)
    POL.write_text(pol)

    sc = SC.read_text()
    if SC_TEXT[0] in sc:
        SC.write_text(sc.replace(SC_TEXT[0], SC_TEXT[1]))
    print(f"news +{len(added)} (total {len(news)})")


if __name__ == "__main__":
    main()
