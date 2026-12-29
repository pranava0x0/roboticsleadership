"""Curate the 2026-12-29 refresh into news.json, policies.json, companies.json and china_plans.json.

Re-runnable: records already present (by id) are skipped. New records are
prepended newest first; the archive's own order is left alone. policies.json,
companies.json and china_plans.json are edited by text splice so the rest of
each file keeps its bytes.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEWS = ROOT / "docs/data/news.json"
POL = ROOT / "docs/data/policies.json"
COS = ROOT / "docs/data/companies.json"
PLANS = ROOT / "docs/data/china_plans.json"


def rec(id, date, title, summary, category, source, source_type, source_url, themes, tags,
        sources, companies=(), sentiment="Neutral", confidence="High", policies=()):
    return {
        "id": id, "date": date, "title": title, "summary": summary, "category": category,
        "source": source, "source_type": source_type, "source_url": source_url,
        "companies": list(companies), "policies": list(policies), "themes": themes,
        "sentiment": sentiment, "confidence": confidence, "tags": tags,
        "sources": [{"url": u, "label": l} for u, l in sources],
    }


SHANGHAI_URL = "https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html"
FCC_PI = "https://www.federalregister.gov/public-inspection/2026-26475/promoting-the-integrity-and-security-of-telecommunications-certification-bodies-measurement"

# Newest first; within a date, the order is the order the front page should take.
NEW_NEWS = [
    rec(
        "robbyant-series-a-rmb6b-2026-12", "2026-12-29",
        "Ant Group's robot-model company Robbyant raises RMB 6 billion (about $884 million) in its first outside round",
        "Robbyant said it closed a RMB 6 billion Series A with more than 20 investors, among them China Telecom's AI fund, Inovance's investment arm, Lens Technology, Shenzhen Capital Group, Legend Capital, Primavera and Cathay Capital, with Ant Group taking part again. "
        "The money goes to robot foundation models and commercial rollout. The company was founded in December 2024, and registry data cited by Zhidongxi show this is its first round. "
        "No valuation was disclosed. Chinese press calls it the largest single embodied-AI round in Shanghai.",
        "Funding", "The Paper, via Tencent News (Chinese)", "Secondary",
        "https://news.qq.com/rain/a/20261229A08BQZ00",
        ["china-scale", "foundation-models"], ["funding", "series-a", "embodied-ai", "china", "ant-group"],
        [("https://news.qq.com/rain/a/20261229A08BQZ00", "The Paper, company announcement and investors (Chinese)"),
         ("https://technode.com/2026/12/29/ant-groups-robotics-startup-robbyant-raises-nearly-900-million-in-series-a-funding/", "TechNode"),
         ("https://news.qq.com/rain/a/20261229A09YTD00", "Zhidongxi, with the CEO's staff letter (Chinese)")],
        companies=["robbyant"],
    ),
    rec(
        "shanghai-intelligent-economy-plan-2026-12", "2026-12-29",
        "Shanghai sets a target of 20,000 embodied-AI robots in real use by 2028, inside a plan for an AI industry above RMB 850 billion",
        "The city government's plan (沪府办发〔2026〕31号, issued Dec 14 and published Dec 29) aims by 2028 for 20,000 embodied-AI robots applied in real settings, 85% agent use in key fields, more than 3,000 new AI firms and an AI industry above RMB 850 billion (about $125 billion). "
        "Its embodied-AI item calls for work on robot models, operating systems, chips, batteries, joint modules and dexterous hands, for real-world data collection, and for pilots in manufacturing, health and elder care, and retail. "
        "It sits beside Shanghai's 2025 embodied-AI plan, which counted firms, products and a RMB 50 billion core industry rather than robots in use.",
        "Policy", "Shanghai Municipal Government", "Primary", SHANGHAI_URL,
        ["china-scale", "policy-momentum"], ["china", "shanghai", "industrial-policy", "embodied-ai", "deployment-target"],
        [(SHANGHAI_URL, "Plan text (Chinese)"),
         ("https://www.chinanews.com/cj/2026/12-29/10756726.shtml", "China News Service (Chinese)")],
    ),
    rec(
        "korea-humanoid-safety-guide-2026-12", "2026-12-29",
        "South Korea's industry and labor ministries publish a humanoid safety guide that allows work without fences after a risk assessment",
        "The voluntary guide covers two-legged and wheeled humanoids under three hazard groups (falls, collisions and crushing, battery and electrical) and comes with a self-check list. "
        "A workplace may run humanoids without safety fences once it completes a risk assessment and the task-specific measures required under the Occupational Safety and Health Act; isolation is still required where residual risk is high, and research labs and data-collection sites get simpler criteria. "
        "The ministries say it sets site rules before international standards exist and will brief companies in January. It is guidance, not a binding standard.",
        "Policy", "Ministry of Trade, Industry and Energy (Korea)", "Primary",
        "https://www.motie.go.kr/kor/article/ATCL3f49a5a8c/172594/view",
        ["policy-momentum", "industrial-deployments"], ["korea", "safety", "humanoid", "standards", "workplace"],
        [("https://www.motie.go.kr/kor/article/ATCL3f49a5a8c/172594/view", "MOTIE and MOEL joint release (Korean)"),
         ("https://www.koreaherald.com/article/10983164", "Korea Herald")],
    ),
    rec(
        "fcc-test-lab-further-notice-2026-12", "2026-12-29",
        "FCC asks for comments by Jan 28 on wider bans for test labs linked to foreign adversaries and on moving self-declared testing onshore",
        "The further notice in ET Docket 24-136 (FCC 26-73, Federal Register 2026-26475, published Dec 29) proposes legal-entity identifiers for test labs, certification bodies and accreditors, "
        "wider participation bans that would reach entities linked to foreign adversaries, and a rule that testing for a Supplier's Declaration of Conformity take place in the United States or a reciprocal economy. "
        "Comments are due 30 days after publication and replies 60 days after. It is a proposal; the final rule on test-lab recognition published Dec 28. Robots and drones with radios are reached only through their testing and certification.",
        "Policy", "Federal Register", "Primary", FCC_PI,
        ["policy-momentum", "us-supply-chain"], ["fcc", "equipment-authorization", "test-labs", "comment-period"],
        [(FCC_PI, "Federal Register public inspection, 2026-26475"),
         ("https://public-inspection.federalregister.gov/2026-26475.pdf", "Notice PDF")],
        policies=["fcc-et-24-136-test-lab-fnprm-2026"],
    ),
    rec(
        "ubtech-yancheng-contract-2026-12", "2026-12-29",
        "UBTech wins a RMB 244 million (about $36 million) contract to equip a humanoid manufacturing base in Yancheng",
        "A winning-bid notice on the Yancheng public-resource trading platform, as reported by Time Finance and Gelonghui, names UBTech for a RMB 244 million project in the Yannan high-tech zone with a 365-day build. "
        "The buyer is Yancheng Haishu Intelligent Technology. UBTech is to supply a mixed fleet of industrial, wheeled, service and lifelike humanoids with hands, battery-swap stations, data-collection terminals, simulation workstations and an embodied-AI platform. "
        "The buyer's ownership has not been established, so this record does not call it a government purchase.",
        "Deployment", "Time Finance, via Tencent News (Chinese)", "Secondary",
        "https://news.qq.com/rain/a/20261229A0E8UD00",
        ["china-scale", "industrial-deployments"], ["ubtech", "contract", "humanoid", "china"],
        [("https://news.qq.com/rain/a/20261229A0E8UD00", "Time Finance, citing the bid notice (Chinese)"),
         ("https://finance.sina.com.cn/stock/bxjj/2026-12-29/doc-inkfurpq1860213.shtml", "Gelonghui via Sina Finance (Chinese)")],
        companies=["ubtech"], confidence="Medium",
    ),
    rec(
        "agibot-nora-launch-2026-12", "2026-12-29",
        "AgiBot launches NORA, a 174 cm humanoid for entertainment and retail, with a commercial version due in 2027",
        "AgiBot says NORA stands 174 cm, weighs 49 kg, has 103 degrees of freedom including 21 in each hand, and can perform about 30 dance styles. "
        "It is aimed at stage shows and shops; a commercial version is due in 2027 and no price was given. All specifications are the company's.",
        "Competitive", "Yicai (Chinese)", "Secondary",
        "https://m.yicai.com/news/103511573.html",
        ["china-scale"], ["agibot", "humanoid", "product-launch", "china"],
        [("https://m.yicai.com/news/103511573.html", "Yicai (Chinese)"),
         ("https://technode.com/2026/12/29/agibot-debuts-nora-humanoid-robot-with-human-like-looks-dance-skills-and-outfit-changing-capabilities/", "TechNode")],
        companies=["agibot"],
    ),
    rec(
        "youibot-hk-ipo-delayed-2026-12", "2026-12-28",
        "Youibot postpones its Hong Kong listing two days before trading was due to start, and will refund subscriptions",
        "Hefei's Youibot (03671.HK) said on Dec 28 that it would delay its global offering and listing, citing factors including current market conditions, and gave no new date. "
        "It had closed the book on a HK$563 million offer at HK$16.20 a share and was due to start trading on Dec 30 as a Chapter 18C listing; money is refunded without interest. "
        "A test-equipment maker due to list the same day delayed too.",
        "Funding", "The Paper, via East Money (Chinese)", "Secondary",
        "https://finance.eastmoney.com/a/202612293966592683.html",
        ["china-scale"], ["ipo", "hong-kong", "mobile-manipulation", "china"],
        [("https://finance.eastmoney.com/a/202612293966592683.html", "The Paper via East Money, on both companies' announcements (Chinese)"),
         ("https://robot.ofweek.com/2026-12/ART-8321202-12003-30718988.html", "OFweek Robot (Chinese)")],
        sentiment="Negative",
    ),
    rec(
        "ces-2027-robotics-exhibitors-china-us-2026-12", "2026-12-28",
        "Chinese companies outnumber American ones among CES 2027 robotics exhibitors, 237 to 212, by CTA's count",
        "Seoul Economic Daily, citing the Consumer Technology Association's list as of Dec 24, counts 793 exhibitors in the robotics category: 237 from China, 212 from the United States and 145 from South Korea. "
        "China had 149 at CES 2026, when the US led. The count is of exhibitors in one category at one trade show, not output or capability.",
        "Competitive", "Seoul Economic Daily", "Secondary",
        "https://en.sedaily.com/business/2026/12/28/chinese-robot-firms-surge-59-percent-overtake-us-at-ces-2027",
        ["china-scale"], ["ces", "trade-show", "exhibitors", "china", "korea"],
        [("https://en.sedaily.com/business/2026/12/28/chinese-robot-firms-surge-59-percent-overtake-us-at-ces-2027", "Seoul Economic Daily, citing CTA")],
        confidence="Medium",
    ),
    rec(
        "unitree-dex5s-open-source-2026-12", "2026-12-28",
        "Unitree open-sources control code that lets its Dex5-S hand spin a pen and copy finger motion seen by an ordinary camera",
        "Unitree released reinforcement-learning and world-model control trained in parallel simulation, and glove-free teleoperation of all 22 degrees of freedom from a standard camera. "
        "TechNode gives the hand's starting price as RMB 39,900 (about $5,900). Unitree gave no success rates.",
        "Research", "TechNode", "Secondary",
        "https://technode.com/2026/12/29/unitree-open-sources-robotic-hand-controls-for-pen-spinning-and-camera-based-motion-tracking/",
        ["china-scale", "foundation-models"], ["unitree", "dexterous-hands", "open-source", "china"],
        [("https://technode.com/2026/12/29/unitree-open-sources-robotic-hand-controls-for-pen-spinning-and-camera-based-motion-tracking/", "TechNode"),
         ("https://news.qq.com/rain/a/20261228A0F05R00", "Tencent News (Chinese)")],
        companies=["unitree"],
    ),
    rec(
        "tencent-hunyuan-hypa-2026-12", "2026-12-28",
        "Tencent's Hunyuan team releases Hypa, which runs robot arms through the same agent tooling used for coding",
        "Hypa (Hunyuan Physical Agent) gives an agent five interfaces to a robot: its specification, its state, camera and depth observations, motion commands, and a call to end the task. "
        "Tencent trained Hy4-Hypa on 300,000 general agent trajectories and 100,000 robot manipulation trajectories, and says average success on two dual-arm simulation benchmarks rose from 34.0% to 64.7%, with per-task cost down from $1.28 to $0.52. "
        "All results are in simulation and are Tencent's; real-robot tests come next.",
        "Research", "Pandaily", "Secondary",
        "https://pandaily.com/tencent-hunyuan-hypa-physical-agent-hy4-hypa-robot-control",
        ["china-scale", "foundation-models"], ["tencent", "agents", "robot-models", "simulation", "china"],
        [("https://pandaily.com/tencent-hunyuan-hypa-physical-agent-hy4-hypa-robot-control", "Pandaily, citing IT Home")],
        confidence="Medium",
    ),
    rec(
        "byd-horizon-robotics-stake-2026-12", "2026-12-27",
        "BYD agrees to buy about HK$390 million of new Horizon Robotics shares and adds embodied AI to their partnership",
        "Under the Dec 25 agreement BYD subscribes for 113.4 million new Class B shares at HK$3.439, about HK$390 million, plus 92.9 million warrants at HK$4.20 that would take the total to about HK$780 million. "
        "A five-year framework extends the companies' work from driver assistance and chips to embodied intelligence. Horizon's shareholders must approve it.",
        "Funding", "CnEVPost", "Secondary",
        "https://cnevpost.com/2026/12/27/byd-increase-stake-horizon-robotics-deepening-smart-driving-ties/",
        ["china-scale"], ["byd", "horizon-robotics", "chips", "investment", "china"],
        [("https://cnevpost.com/2026/12/27/byd-increase-stake-horizon-robotics-deepening-smart-driving-ties/", "CnEVPost, citing the HKEX filing"),
         ("https://finance.sina.com.cn/cj/2026-12-28/doc-inkfssvz4610243.shtml", "Sina Finance (Chinese)")],
    ),
    rec(
        "penghu-underwater-drone-2026-12", "2026-12-27",
        "Taiwan's coast guard recovers a suspected Chinese underwater drone on a Penghu beach, marked with a Chinese defence firm's name",
        "The torpedo-shaped vehicle is about 5 m long and 1 m wide, weighs roughly a tonne, and bears the name of Xi'an Tianhe Defense Technology, a listed Chinese defence company, CNA reports. "
        "It was sent to Taipei for examination. No operator or mission has been confirmed, and the maker is known only from the marking.",
        "Geopolitics", "Focus Taiwan (CNA)", "Secondary",
        "https://focustaiwan.tw/society/202612270013",
        ["defense-procurement"], ["taiwan", "underwater-drone", "uuv", "china", "defense"],
        [("https://focustaiwan.tw/society/202612270013", "Focus Taiwan (CNA), citing the Coast Guard Administration"),
         ("https://www.taipeitimes.com/News/taiwan/archives/2026/12/28/2003870207", "Taipei Times")],
    ),
    rec(
        "mirros-three-rounds-100m-2026-12", "2026-12-27",
        "MirroS, a six-month-old Chinese physical-AI model company, says it has raised more than $100 million in three rounds",
        "36Kr reports that the latest round brings in Hesai, Fortune Capital, CDB Capital, Li Auto and a Zhongguancun Science City fund; HSG led the first round. "
        "MirroS models the physical world through code and works with hardware partners instead of building robots. It plans a first foundation model in early 2027. The amounts are the company's.",
        "Funding", "36Kr (Chinese)", "Secondary",
        "https://eu.36kr.com/zh/p/4131289995912713",
        ["china-scale", "foundation-models"], ["funding", "world-models", "china"],
        [("https://eu.36kr.com/zh/p/4131289995912713", "36Kr (Chinese)"),
         ("https://finance.biggo.com/news/91d18afb-9e13-4460-a213-950385a2c2b0", "BigGo Finance")],
        confidence="Medium",
    ),
]

FNPRM = {
    "id": "fcc-et-24-136-test-lab-fnprm-2026",
    "title": "FCC further notice on test labs and self-declared testing: comments due January 28",
    "type": "Regulation",
    "level": "Federal",
    "state": "N/A",
    "introduced_date": "2026-12-29",
    "status": "Introduced",
    "bill_number": "2026-26475",
    "sponsor": "Federal Communications Commission",
    "summary": "The FCC adopted this further notice (FCC 26-73, ET Docket 24-136) with its test-lab order on October 29, 2026, and it was published in the Federal Register on December 29. "
               "It proposes legal-entity identifiers for test labs, certification bodies and accreditors; participation bans that would reach entities linked to foreign adversaries; and a requirement that testing for a Supplier's Declaration of Conformity happen in the United States or an economy with a reciprocal arrangement. "
               "Comments are due 30 days after publication, January 28, 2027, and replies 60 days after. It is a proposal; the final rule limiting test-lab recognition is tracked separately.",
    "full_text_url": "https://public-inspection.federalregister.gov/2026-26475.pdf",
    "robotics_scope": "Testing and certification of radio-equipped devices, which includes connected robots and drones. Robots are not named.",
    "estimated_budget_usd": None,
    "beneficiaries": [],
    "agency_responsible": [],
    "startup_eligible": False,
    "application_url": None,
    "tags": ["federal-register", "federal", "fcc", "equipment-authorization", "test-labs"],
    "themes": ["policy-momentum", "us-supply-chain"],
    "sources": [{"url": FCC_PI}, {"url": "https://docs.fcc.gov/public/attachments/FCC-26-73A1.pdf", "title": "FCC 26-73, order and further notice"}],
    "last_updated": "2026-12-29",
    "comment_deadline": "2027-01-28",
}

ROBBYANT = {
    "id": "robbyant",
    "name": "Robbyant",
    "founded": "2024",
    "hq": {"city": "Shanghai", "state": None, "country": "China"},
    "website": "https://www.robbyant.com",
    "funding_rounds": [
        {
            "date": "2026-12",
            "round": "Series A",
            "amount_usd": 884000000,
            "valuation_usd": None,
            "investors": ["China Telecom AI fund", "Inovance", "Lens Technology", "Shenzhen Capital Group", "Legend Capital",
                          "Primavera Capital", "Cathay Capital", "Beijing Robot Fund", "Ant Group"],
            "url": "https://technode.com/2026/12/29/ant-groups-robotics-startup-robbyant-raises-nearly-900-million-in-series-a-funding/",
            "confidence": "reported",
            "financing_type": "equity",
        }
    ],
    "total_funding_usd": 884000000,
    "latest_valuation_usd": None,
    "robot_types": ["foundation_model"],
    "primary_use_case": "robot foundation models (the LingBot series) for manipulation, navigation and touch, from Ant Group",
    "flagship_product": "LingBot open models",
    "deployments": [],
    "headcount": None,
    "headcount_date": None,
    "target_price_usd": None,
    "open_source": True,
    "us_manufactured": False,
    "defense_contracts": False,
    "founders": [],
    "ceo": "Zhu Xing",
    "tags": ["china", "embodied-ai", "foundation-models", "ant-group"],
    "data_confidence": "medium",
    "sources": [
        {"url": "https://technode.com/2026/12/29/ant-groups-robotics-startup-robbyant-raises-nearly-900-million-in-series-a-funding/"},
        {"url": "https://news.qq.com/rain/a/20261229A09YTD00"},
    ],
    "last_updated": "2026-12-29",
    "themes": ["foundation-models", "china-scale"],
    "map_category": "brains",
}

SHANGHAI_PLAN = {
    "id": "shanghai-intelligent-economy-2026-2028",
    "series": "shanghai-embodied",
    "short_en": "Shanghai 2026",
    "title_en": "Shanghai Implementation Plan for Advancing 'Model-Shaped Shanghai' and Accelerating the Intelligent Economy",
    "title_zh": "上海市关于深入推进“模塑申城”加快智能经济发展的实施方案",
    "issuer_en": "General Office of Shanghai Municipal People's Government",
    "level": "municipal",
    "issued": "2026-12-14",
    "period": "2026-2028",
    "status": "in force",
    "doc_number": "沪府办发〔2026〕31号",
    "url_zh": SHANGHAI_URL,
    "url_en": None,
    "translation": "ours",
    "changes": [
        "Versus Shanghai 2025: The first Shanghai target that counts robots in use (20,000 by 2028). The 2025 plan counted breakthroughs, firms, products and a RMB 50 billion core industry; this one is an AI-wide plan with embodied AI as one item, so its RMB 850 billion covers all of AI and does not compare with the 2025 figure."
    ],
    "targets": [
        {"category": "deployment", "text_en": "20,000 embodied-AI robots applied in real settings by 2028",
         "quote_zh": "推动2万台具身智能机器人实景应用", "section": "一、工作目标", "deadline": "2028"},
        {"category": "production", "text_en": "AI industry above RMB 850 billion (all of AI, not robots alone)",
         "quote_zh": "带动人工智能产业规模超8500亿元", "section": "一、工作目标", "deadline": "2028"},
        {"category": "firms", "text_en": "Incubate more than 3,000 new AI firms",
         "quote_zh": "孵化人工智能相关创新企业3000家以上", "section": "一、工作目标", "deadline": "2028"},
        {"category": "other", "text_en": "Work on embodied models, operating systems, chips, high-performance batteries, joint modules and dexterous hands (no numbers)",
         "quote_zh": "加强具身模型、操作系统、具身智能芯片、高性能电池、关节模组、灵巧手等软硬件攻关", "section": "（八）加快具身智能产品实景推广", "deadline": "2028"},
    ],
}


def splice_first(text: str, obj: dict, indent: str) -> str:
    """Insert obj as the first element of a top-level JSON array."""
    body = json.dumps(obj, indent=2, ensure_ascii=False)
    body = "\n".join(indent + line for line in body.splitlines())
    i = text.index("[") + 1
    return text[:i] + "\n" + body + "," + text[i:]


def main() -> None:
    news = json.loads(NEWS.read_text())
    have = {r["id"] for r in news}
    added = [r for r in NEW_NEWS if r["id"] not in have]
    NEWS.write_text(json.dumps(added + news, indent=2, ensure_ascii=False) + "\n")

    pol = POL.read_text()
    if f'"id": "{FNPRM["id"]}"' not in pol:
        pol = splice_first(pol, FNPRM, "  ")
        POL.write_text(pol)
    json.loads(POL.read_text())

    cos = COS.read_text()
    if '"id": "robbyant"' not in cos:
        body = "\n".join("  " + l for l in json.dumps(ROBBYANT, indent=2, ensure_ascii=False).splitlines())
        j = cos.rstrip().rindex("]")
        cos = cos[:j].rstrip() + ",\n" + body + "\n]\n"
        COS.write_text(cos)
    json.loads(COS.read_text())

    plans = PLANS.read_text()
    if f'"id": "{SHANGHAI_PLAN["id"]}"' not in plans:
        k = plans.index('"id": "shanghai-embodied-ai-2025"')
        start = plans.rindex("{", 0, k)
        line_start = plans.rindex("\n", 0, start) + 1
        indent = plans[line_start:start]
        body = "\n".join(indent + l for l in json.dumps(SHANGHAI_PLAN, indent=2, ensure_ascii=False).splitlines())
        plans = plans[:line_start] + body + ",\n" + plans[line_start:]
        PLANS.write_text(plans)
    json.loads(PLANS.read_text())
    print(f"news +{len(added)} (total {len(news) + len(added)})")


if __name__ == "__main__":
    main()
