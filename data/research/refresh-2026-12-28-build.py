"""Curate the 2026-12-28 refresh into news.json / policies.json and china.html.

Re-runnable: records already present (by id) are skipped; scraped candidates
listed in DROP are removed only if still flagged for review. New records are
prepended newest first; the archive's own order is left alone.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEWS = ROOT / "docs/data/news.json"
POL = ROOT / "docs/data/policies.json"
CHINA = ROOT / "docs/china.html"


def rec(id, date, title, summary, category, source, source_type, source_url, themes, tags,
        sources, companies=(), sentiment="Neutral", confidence="High", policies=()):
    return {
        "id": id, "date": date, "title": title, "summary": summary, "category": category,
        "source": source, "source_type": source_type, "source_url": source_url,
        "companies": list(companies), "policies": list(policies), "themes": themes,
        "sentiment": sentiment, "confidence": confidence, "tags": tags,
        "sources": [{"url": u, "label": l} for u, l in sources],
    }


NEW_NEWS = [
    rec(
        "china-draft-ai-law-first-reading-2026-12", "2026-12-28",
        "China's draft AI law, six chapters and 81 articles, gets its first reading at the NPC Standing Committee",
        "Lawmakers began reading the draft Artificial Intelligence Law at the Standing Committee session that runs Dec 28-31, Xinhua reported. "
        "It sets up a national coordination mechanism, tiered and category-based governance, specific rules for \"key AI technologies\", and life-cycle safety risk controls. "
        "The full text has not been published, and the published summaries do not mention robots or embodied AI. "
        "Drafts are usually posted on npc.gov.cn for public comment after a first reading.",
        "Policy", "Xinhua, via China Daily", "Primary",
        "https://www.chinadaily.com.cn/a/202612/28/WS6b31c8a6e4b03ebf851a4b4b.html",
        ["china-scale", "policy-momentum"], ["ai-law", "npc", "governance", "china"],
        [("https://www.chinadaily.com.cn/a/202612/28/WS6b31c8a6e4b03ebf851a4b4b.html", "Xinhua via China Daily"),
         ("https://www.sohu.com/a/1120777849_122014422", "Jiemian via Sohu (Chinese)")],
    ),
    rec(
        "s6088-trump-will-not-sign-law-jan-1-2026-12", "2026-12-27",
        "Trump says he will not sign the chip export bill, S. 6088, and AP reports it becomes law on Jan. 1 without his signature",
        "On Dec 27 the President called the Export Controls Modernization Act \"bad and dangerous\" but wrote: \"I will allow this misguided Legislation to move forward.\" "
        "Three days earlier he had said he would sign it. AP reports it becomes law on Jan. 1. "
        "The bill requires licences for advanced chips sold to companies in China and other Country Group D:5 countries and excludes chips not designed or marketed for data centers, "
        "which leaves on-robot modules such as Nvidia's Jetson outside it.",
        "Policy", "AP, via Chicago Tribune", "Secondary",
        "https://www.chicagotribune.com/2026/12/27/trump-not-sign-chips-export-bill/",
        ["us-supply-chain", "policy-momentum"], ["export-controls", "chips", "congress", "s6088"],
        [("https://www.chicagotribune.com/2026/12/27/trump-not-sign-chips-export-bill/", "AP via Chicago Tribune"),
         ("https://www.congress.gov/bill/119th-congress/senate-bill/6088/text", "S. 6088 text")],
        policies=["s6088-export-controls-modernization-act"],
    ),
    rec(
        "dexmal-dm1-flash-open-source-2026-12", "2026-12-28",
        "Dexmal open-sources DM1-Flash, a 5-billion-parameter robot model it says succeeded on 63% of 534 real-robot trials",
        "Beijing's Dexmal released the weights and inference code for DM1-Flash on GitHub and Hugging Face. "
        "In its own zero-shot test of 178 tasks and 534 trials the model succeeded 336 times (62.92%), against 24.16% for its earlier DM0.5; with reasoning off the rate was 54.87%. "
        "Dexmal says it was pretrained on more than 1 million hours of robot data, including first-person video and simulation. All figures are the company's.",
        "Research", "Pandaily", "Secondary",
        "https://pandaily.com/dexmal-open-sources-dm1-flash-5b-embodied-foundation-model",
        ["china-scale", "foundation-models"], ["dexmal", "open-source", "foundation-model", "china"],
        [("https://pandaily.com/dexmal-open-sources-dm1-flash-5b-embodied-foundation-model", "Pandaily"),
         ("https://github.com/dexmal", "Dexmal on GitHub")],
        confidence="Medium",
    ),
    rec(
        "idc-humanoid-shipments-2026-forecast-70k-2026-12", "2026-12-28",
        "IDC expects about 70,000 humanoid robots to ship worldwide in 2026, up from 18,000 in 2025",
        "IDC China told National Business Daily it expects 2026 shipments of about 70,000 humanoids, up 289%. "
        "It is a shipment forecast, so it does not compare with CCID's count of Chinese output (40,000+ in the first half). "
        "The report says research, exhibition and government data-collection centres took 83.8% of shipments in 2025 and 69.8% in the first half of 2026.",
        "Supply Chain", "National Business Daily, via East Money", "Secondary",
        "https://wap.eastmoney.com/a/202612283965313154.html",
        ["china-scale", "cost-trajectory"], ["idc", "humanoid", "shipments", "forecast"],
        [("https://wap.eastmoney.com/a/202612283965313154.html", "National Business Daily via East Money (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "korea-magnet-imports-china-share-nov-2026-12", "2026-12-28",
        "China supplied 96.9% of the permanent magnets South Korea imported in November, by weight",
        "Korea Customs Service figures cited by Global Economic show 1,075 tonnes of metal permanent magnets imported in November, 96.9% of it from China, against 92.9% a year earlier and 93.5% for 2025. "
        "The paper ties the figure to Samsung's and LG's humanoid plans and to China's pause on its October 2025 rare-earth export controls, which runs to Jan. 10. "
        "The count covers all metal permanent magnets, not only those for robot motors.",
        "Supply Chain", "Global Economic", "Secondary",
        "https://www.g-enews.com/article/IT-Science/2026/12/202612271731125985fbbec65dfb_1",
        ["china-scale", "us-supply-chain"], ["rare-earths", "magnets", "korea", "imports"],
        [("https://www.g-enews.com/article/IT-Science/2026/12/202612271731125985fbbec65dfb_1", "Global Economic (Korean)")],
        confidence="Medium",
    ),
    rec(
        "inovance-40000th-industrial-robot-nanjing-2026-12", "2026-12-26",
        "Inovance rolls its 40,000th industrial robot of the year off the line in Nanjing",
        "Inovance, a Chinese automation maker, marked its 40,000th industrial robot of 2026 at its Jiangning base on Dec 26. "
        "The district says the base produced RMB 1.65 billion (about $243 million) of output from January to November, up nearly 50%, "
        "and will have capacity for 120,000 robots and 280,000 sets of related products a year when fully built; a second phase is about to start.",
        "Deployment", "Jiangning district report, via ifeng", "Primary",
        "https://feng.ifeng.com/c/8zAkFe40Wfr",
        ["china-scale", "industrial-deployments"], ["inovance", "industrial-robots", "nanjing", "china"],
        [("https://feng.ifeng.com/c/8zAkFe40Wfr", "Jiangning district via ifeng (Chinese)"),
         ("https://m.sohu.com/a/1120409800_121448078", "Sohu (Chinese)")],
        sentiment="Positive",
    ),
    rec(
        "tesla-first-cybercab-customer-delivery-2026-12", "2026-12-28",
        "Tesla delivers its first Cybercab to an outside buyer while NHTSA's compliance probe stays open",
        "Elon Musk posted on Dec 23 that Tesla had made its first Cybercab delivery to an external customer, Reuters reported on Dec 28. "
        "The two-seater has no steering wheel or pedals, is offered to select buyers at $29,990 plus $299 a month, and can be used only where Tesla's robotaxi service is approved. "
        "NHTSA opened a probe in September into how Tesla self-certified the car, covering about 1,000 vehicles; Reuters notes that is not a finding of a violation.",
        "Deployment", "Reuters, via Insurance Journal", "Secondary",
        "https://www.insurancejournal.com/news/national/2026/12/28/897069.htm",
        ["physical-ai", "industrial-deployments"], ["tesla", "robotaxi", "cybercab", "nhtsa"],
        [("https://www.insurancejournal.com/news/national/2026/12/28/897069.htm", "Reuters via Insurance Journal")],
        companies=["tesla-optimus"],
    ),
    rec(
        "agibot-chimelong-600-robots-2026-12", "2026-12-26",
        "AgiBot says more than 600 of its robots now work at Chimelong's Hengqin park, twice the number at opening",
        "AgiBot says over 600 robots sit at more than 100 points in the Chimelong park, up from 300 announced at its Sept 24 opening. "
        "From opening to Nov 30 it counts over 3 million visitor interactions, 118,000 hours online and 4,000 km walked. "
        "These are company figures, and hours online are not autonomous working hours.",
        "Deployment", "Shangguan News, via East Money", "Secondary",
        "https://finance.eastmoney.com/a/202612273965295517.html",
        ["china-scale", "industrial-deployments"], ["agibot", "humanoid", "theme-park", "china"],
        [("https://finance.eastmoney.com/a/202612273965295517.html", "Shangguan News via East Money (Chinese)"),
         ("https://finance.china.com/TMT/13004688/20261226/50089520.html", "China.com Finance (Chinese)")],
        companies=["agibot"], confidence="Medium",
    ),
    rec(
        "xpeng-turing-chip-unit-l4-trucks-2026-12", "2026-12-28",
        "XPeng's Turing chip company signs a framework deal to build Level 4 controllers for heavy trucks",
        "Jirui Zhixin, the XPeng company that holds its Turing AI chip business, signed a three-way framework agreement with autonomous-driving firm Sinian Zhijia and Joyson's Joynext "
        "to build high-compute domain controllers and Level 4 heavy-load driving systems. "
        "XPeng rates the chip at 750 TOPS and says it already runs in its cars and humanoid robots. It is a framework agreement, with no orders disclosed.",
        "Supply Chain", "ifeng Tech", "Secondary",
        "https://tech.ifeng.com/c/8zDYQevVB74",
        ["china-scale", "physical-ai"], ["xpeng", "chips", "autonomous-trucks", "china"],
        [("https://tech.ifeng.com/c/8zDYQevVB74", "ifeng Tech (Chinese)"),
         ("https://news.qq.com/rain/a/20261228A0ADZZ00", "National Business Daily via QQ (Chinese)")],
        companies=["xpeng-robotics"],
    ),
    rec(
        "lingtong-figurobot-pre-a-2026-12", "2026-12-28",
        "LingTong Robot, a maker of desktop-size humanoids, raises a Pre-A of nearly RMB 100 million",
        "LingTong (FIGUROBOT) says West Lake Sci-Tech Investment and Qingzhi Capital backed the round, which pays for deliveries, a production plant and product work. "
        "It sells a humanoid about 60 cm tall, a 28 cm head-and-torso robot crowdfunded in Japan, and a research model. "
        "Nearly RMB 100 million is under $14.7 million.",
        "Funding", "Stockstar (company release)", "Primary",
        "https://finance.stockstar.com/IG2026122800015786.shtml",
        ["china-scale", "cost-trajectory"], ["lingtong", "humanoid", "funding", "china"],
        [("https://finance.stockstar.com/IG2026122800015786.shtml", "Company release via Stockstar (Chinese)"),
         ("https://auto.gasgoo.com/news/202612/28I70482305C601.shtml", "Gasgoo (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "yiru-jingzhi-urology-robot-pre-a-2026-12", "2026-12-28",
        "Beijing surgical-robot maker Yiru Jingzhi raises a Pre-A of tens of millions of yuan for kidney-stone robots",
        "Bohang Capital led the round, with Qichen Guanzhen, Zhongqi Capital and Jinke Junchuang following. "
        "Yiru Jingzhi's ultrasound-guided kidney puncture robot has finished a 148-case registration trial and has filed for approval, which the company expects in the first quarter of 2027.",
        "Funding", "PEdaily", "Secondary",
        "https://news.pedaily.cn/202612/573762.shtml",
        ["china-scale"], ["surgical-robots", "medical", "funding", "china"],
        [("https://news.pedaily.cn/202612/573762.shtml", "PEdaily (Chinese)")],
    ),
    rec(
        "faraday-ffr-san-bernardino-robot-plant-trial-2026-12", "2026-12-28",
        "Faraday Future's robot unit says trial production has begun at a San Bernardino plant designed for 10,000 robots",
        "In Jia Yueting's weekly update, FF Robotics said its new San Bernardino plant started trial production this week, with design capacity of 10,000 units and staged expansion. "
        "It also said a new quadruped will be shown in Las Vegas in January. These are company statements; no output figures were given.",
        "Supply Chain", "IT Home, via Sina Tech", "Secondary",
        "https://finance.sina.com.cn/tech/digi/2026-12-28/doc-inkfrzyq6060077.shtml",
        ["us-supply-chain"], ["faraday-future", "manufacturing", "california"],
        [("https://finance.sina.com.cn/tech/digi/2026-12-28/doc-inkfrzyq6060077.shtml", "IT Home via Sina Tech (Chinese)")],
        confidence="Medium",
    ),
]

NEW_NEWS += [
    rec(
        "lingchu-li-ning-warehouse-picking-2026-12", "2026-12-25",
        "Lingchu Intelligence says its wheeled humanoids pick boxed shoes on live orders at a Li Ning warehouse",
        "Shanghai's Xuhui district reported that robots from Lingchu Intelligence pick shoe boxes out of mixed totes at Li Ning's East China logistics centre and fill real orders, with people handling exceptions. "
        "The company gives 190 boxes an hour detected and picking accuracy above 99%; it did not say how many robots are at work.",
        "Deployment", "Xuhui district account, via QQ News", "Primary",
        "https://news.qq.com/rain/a/20261225A0HKNG00",
        ["china-scale", "industrial-deployments"], ["lingchu", "humanoid", "warehouse", "logistics", "china"],
        [("https://news.qq.com/rain/a/20261225A0HKNG00", "Xuhui district via QQ News (Chinese)"),
         ("https://www.jfdaily.com/sgh/detail?id=4120160", "Shangguan News (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "china-data-bureau-2027-embodied-datasets-2026-12", "2026-12-25",
        "China's National Data Bureau puts multimodal datasets on its 2027 list as AI extends into embodied intelligence",
        "At the 2027 national data work conference on Dec 25, bureau head Liu Liehong said next year's work should follow AI as it moves toward agents and extends to embodied intelligence and the physical world, "
        "and should strengthen high-quality multimodal datasets. The readout sets no robot-specific target or budget.",
        "Policy", "National data work conference readout, reposted by smartcity.team", "Secondary",
        "https://www.smartcity.team/news/2026chinadatawork/",
        ["china-scale", "policy-momentum"], ["national-data-bureau", "datasets", "embodied-ai", "china"],
        [("https://www.smartcity.team/news/2026chinadatawork/", "Conference readout, reposted (Chinese)"),
         ("https://cj.sina.com.cn/articles/view/5182171545/134e1a99902002m98b", "Jiemian via Sina Finance (Chinese)")],
        confidence="Medium",
    ),
]

POLICY_TEXT = {
    "s6088-export-controls-modernization-act": (
        "It was presented to him on Dec 21; Congress.gov still listed that as the latest action on Dec 27.",
        "It was presented to him on Dec 21. On Dec 27 he wrote that he would not sign it but \"will allow this misguided Legislation to move forward\"; AP reports it becomes law on Jan. 1 without his signature.",
    ),
    "fcc-et-24-136-china-test-labs-2026": (
        "it was filed for public inspection on December 23 and publishes in the Federal Register on December 28 (2026-26331), taking effect 60 days later.",
        "it was published in the Federal Register on December 28 (91 FR 86069, document 2026-26331) and takes effect February 26, 2027.",
    ),
}
POLICY_URLS = {
    "fcc-et-24-136-china-test-labs-2026": (
        "https://public-inspection.federalregister.gov/2026-26331.pdf",
        "https://www.federalregister.gov/documents/2026/12/28/2026-26331/promoting-the-integrity-and-security-of-telecommunications-certification-bodies-measurement",
    ),
}
POLICY_SOURCES = [
    # (old JSON text, new JSON text), applied once while the old text is there.
    ('{\n        "url": "https://public-inspection.federalregister.gov/2026-26331.pdf"\n      }',
     '{\n        "url": "https://www.federalregister.gov/documents/2026/12/28/2026-26331/promoting-the-integrity-and-security-of-telecommunications-certification-bodies-measurement"\n      }'),
]
S6088_AP = "https://www.chicagotribune.com/2026/12/27/trump-not-sign-chips-export-bill/"
LAST_UPDATED = {"s6088-export-controls-modernization-act", "fcc-et-24-136-china-test-labs-2026"}

CHINA_TEXT = (
    "Passed Congress Dec 21, 2026; unsigned as of Dec 27",
    "Passed Congress Dec 21, 2026; the President said Dec 27 he will not sign it, and AP reports it becomes law Jan 1, 2027",
)

# Correction (sweep, 2026-12-28): IDC's 77.9% is China's share as a market;
# IDC puts Chinese makers above 95%. The old summary set the 77.9% against
# Counterpoint's makers' share as if they measured the same thing, and the
# TechNode link now returns 404.
IDC_URL = "https://www.idc.com/resource-center/blog/%e5%8d%8a%e5%b9%b4%e5%87%ba%e8%b4%a7-2-5-%e4%b8%87%e5%8f%b0%ef%bc%8c%e5%90%8c%e6%af%94%e5%a2%9e%e9%95%bf432-1%ef%bc%9a%e5%85%a8%e7%90%83%e4%ba%ba%e5%bd%a2%e6%9c%ba%e5%99%a8%e4%ba%ba%e5%95%86%e4%b8%9a/"
CORRECTIONS = {
    "idc-china-humanoid-shipment-share-2026-09": {
        "title": "China took 77.9% of global humanoid shipments as a market in H1 2026, and Chinese makers over 95%, IDC says",
        "summary": "IDC says more than 19,000 humanoids shipped into China in the first half of 2026, up 426.3%, about 77.9% of the global market, and that Chinese makers shipped more than 95% of all humanoids worldwide. "
                   "The first figure counts where robots went and the second who made them, so neither compares directly with Counterpoint's estimate of about 86% for Chinese makers. "
                   "Corrected 2026-12-28: this record first gave the 77.9% as Chinese makers' share.",
        "source": "IDC",
        "source_type": "Primary",
        "source_url": IDC_URL,
        "sources": [
            {"url": IDC_URL, "label": "IDC blog, Sept 29 (Chinese)"},
            {"url": "https://technode.com/2026/09/29/china-accounts-for-77-9-of-global-humanoid-robot-shipments-in-h1-2026-idc-says/", "label": "TechNode (link dead as of 2026-12-28)"},
        ],
    },
}

DROP = {"hn-51077407", "hn-51082764", "rss-dexmal-open-sources-dm1-flash-773"}


def main() -> None:
    news = json.loads(NEWS.read_text())
    news = [r for r in news if not (r["id"] in DROP and r.get("_requires_curator_review"))]
    have = {r["id"] for r in news}
    added = [r for r in NEW_NEWS if r["id"] not in have]
    news = sorted(added, key=lambda r: r["date"], reverse=True) + news
    for r in news:
        if r["id"] in CORRECTIONS and r.get("source") == "TechNode":
            r.update(CORRECTIONS[r["id"]])
    NEWS.write_text(json.dumps(news, indent=2, ensure_ascii=False) + "\n")

    # policies.json is edited by text so the rest of the file keeps its bytes.
    pol = POL.read_text()
    fresh = {pid for pid, (old, _) in POLICY_TEXT.items() if json.dumps(old)[1:-1] in pol}
    for old, new in POLICY_TEXT.values():
        # The texts sit inside JSON strings, so quotes must go in escaped.
        pol = pol.replace(json.dumps(old)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1])
    for old, new in POLICY_URLS.values():
        pol = pol.replace(f'"full_text_url": "{old}"', f'"full_text_url": "{new}"')
    for old, new in POLICY_SOURCES:
        pol = pol.replace(old, new, 1)
    data = json.loads(pol)
    s6088 = next(x for x in data if x["id"] == "s6088-export-controls-modernization-act")
    if not any(x.get("url") == S6088_AP for x in s6088["sources"]):
        last = json.dumps(s6088["sources"][-1]["url"])
        i = pol.index(f'"url": {last}', pol.index('"id": "s6088-export-controls-modernization-act"'))
        j = pol.index("}", i) + 1
        indent = pol[pol.rindex("\n", 0, pol.rindex("{", 0, i)) + 1:pol.rindex("{", 0, i)]
        pol = pol[:j] + ",\n" + indent + "{\n" + indent + '  "url": ' + json.dumps(S6088_AP) + ",\n" + indent + '  "label": "AP via Chicago Tribune, Dec 27"\n' + indent + "}" + pol[j:]
    for pid in LAST_UPDATED & fresh:
        # last_updated is each record's final field, so the first one after its id is its own.
        lu = pol.index('"last_updated": "', pol.index(f'"id": "{pid}"'))
        pol = pol[:lu] + '"last_updated": "2026-12-28"' + pol[lu + len('"last_updated": "YYYY-MM-DD"'):]
    POL.write_text(pol)
    json.loads(POL.read_text())

    china = CHINA.read_text()
    china = china.replace(*CHINA_TEXT)
    china = china.replace("and China’s on its own exports, as of December 27, 2026.", "and China’s on its own exports, as of December 28, 2026.")
    CHINA.write_text(china)
    print(f"news +{len(added)} (total {len(news)})")


if __name__ == "__main__":
    main()
