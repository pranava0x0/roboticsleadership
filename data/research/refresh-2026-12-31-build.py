"""Curate the 2026-12-31 refresh into news.json, policies.json and companies.json.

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


CVSA = "https://www.congress.gov/bill/119th-congress/house-bill/8730/text"
CVSA_NEWS = "https://cnevpost.com/2026/12/31/trump-signs-bill-banning-chinese-cars-from-us-2042/"
MAO = "https://news.qq.com/rain/a/20261231A0A6YL00"
CMPR = "https://media.defense.gov/2026/Dec/29/2004050646/-1/-1/1/2026-CHINA-MILITARY-POWER-REPORT.PDF"
PUDU = ("https://www.roboticstomorrow.com/news/2026/12/30/pudu-robotics-secures-approximately-us150-million"
        "-in-new-funding-post-money-valuation-exceeds-us2-billion/27558/")
JD = "https://finance.sina.com.cn/tech/roll/2026-12-29/doc-inkfuvvk1205829.shtml"
JD2 = "https://heavytechasia.com/jd-com-to-train-100-000-engineers-to-run-robots-remotely/"
QUANXTA = "https://www.ithome.com/1/049/932.htm"
ABOT = "https://arxiv.org/abs/2612.45318"

# Newest first; within a date, the order is the order the front page should take.
NEW_NEWS = [
    rec(
        "cvsa-signed-china-objects-2026-12", "2026-12-31",
        "China objects to the new U.S. law barring Chinese cars and driving software, which Trump signed on Dec 30",
        "Trump signed the Connected Vehicle Security Act on Wednesday, Reuters and Bloomberg reported; China's foreign ministry said on Thursday that it firmly opposes the law. "
        "From January 1, 2027 it bars vehicles from makers tied to China, Russia, Iran or North Korea, along with the software that runs automated driving. "
        "It covers road vehicles only, not other robots. Software that Commerce's existing rule does not reach has until model year 2030, and companies that have sold, built or run fleets of passenger vehicles in the U.S. for at least five years are exempt from the vehicle ban for model years before 2030. "
        "The bans last 15 years unless Commerce extends them.",
        "Policy", "Congress.gov (enrolled text)", "Primary", CVSA,
        ["policy-momentum", "us-supply-chain"], ["connected-vehicles", "robotaxi", "autonomous-vehicles", "china"],
        [(CVSA, "Enrolled text of H.R. 8730"),
         (CVSA_NEWS, "CnEVPost, citing Reuters and Bloomberg on the signing"),
         (MAO, "The Paper on the foreign ministry briefing (Chinese)")],
        policies=["hr8730-connected-vehicle-security-act"],
    ),
    rec(
        "manifold-ai-a1-round-2026-12", "2026-12-31",
        "Manifold AI, which builds world models for robots, raises more than RMB 300 million from Beijing city funds and others",
        "The A1 round is worth about $44 million. New investors include the Zhongguancun Science City fund, Beijing's information-industry and AI funds, and a listed company it did not name. "
        "Manifold says it has raised more than RMB 1 billion (about $147 million) in total since it was founded in May 2025, at a valuation above $1 billion. "
        "The money is for scaling up its physical-AI models. The figures are the company's.",
        "Funding", "National Business Daily, via Eastmoney (Chinese)", "Secondary",
        "https://finance.eastmoney.com/a/202612313969122142.html",
        ["china-scale", "foundation-models"], ["funding", "world-models", "beijing", "china"],
        [("https://finance.eastmoney.com/a/202612313969122142.html", "National Business Daily, via Eastmoney (Chinese)"),
         ("https://www.dahecube.com/live/918655.html", "Dahe Cube (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "ti5-rounds-near-1b-yuan-2026-12", "2026-12-31",
        "Robot-joint maker Ti5 says its recent funding rounds add up to nearly RMB 1 billion",
        "The total, about $147 million, covers several rounds; Ti5 gave no size for any one of them and no valuation. "
        "Investors include state funds from Shanghai's Lingang area and Hangzhou, with China Mobile's fund, Matrix Partners China and SenseTime Guoxiang adding to earlier stakes. "
        "Ti5 sells joint modules to robot makers and says each automated line at its Shanghai plant finishes one every 90 seconds.",
        "Funding", "Zhitong Finance, via Tencent News (Chinese)", "Secondary",
        "https://news.qq.com/rain/a/20261231A0BJU500",
        ["china-scale", "us-supply-chain"], ["funding", "actuators", "joint-modules", "china"],
        [("https://news.qq.com/rain/a/20261231A0BJU500", "Zhitong Finance, via Tencent News (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "qiyuan-10000-units-2026-12", "2026-12-31",
        "Shanghai's Qiyuan says it has built 10,000 personal robots and will start overseas sales in 2027",
        "The count is of robots produced, not sold. It covers small companion machines: the fold-up Q1 and the T1, which switches between wheels and four legs. Prices start at RMB 19,999 (about $2,950), and first customer deliveries were in October. "
        "The number does not compare with full-size humanoid shipments. It is the company's own.",
        "Deployment", "Xinmin Evening News, via Tencent News (Chinese)", "Secondary",
        "https://news.qq.com/rain/a/20261231A05JHC00",
        ["china-scale", "cost-trajectory"], ["qiyuan", "home-robot", "consumer-robots", "production", "china"],
        [("https://news.qq.com/rain/a/20261231A05JHC00", "Xinmin Evening News, via Tencent News (Chinese)")],
        confidence="Medium",
    ),
    rec(
        "geely-evabot-own-plants-2027-2026-12", "2026-12-31",
        "Geely plans to put its EvaBot robot to work in its own car plants and showrooms in 2027",
        "The carmaker set out the plan at an internal briefing on Dec 30, according to Chinese outlet Cailian. It also described EvaCab, a robotaxi business that would bundle vehicles, dispatch and maintenance. "
        "The report gives no robot count, price or budget.",
        "Deployment", "CnEVPost", "Secondary",
        "https://cnevpost.com/2026/12/31/geely-plans-deploy-robot-evabot-specific-scenarios-2027/",
        ["china-scale", "industrial-deployments"], ["geely", "automotive", "factory", "china"],
        [("https://cnevpost.com/2026/12/31/geely-plans-deploy-robot-evabot-specific-scenarios-2027/", "CnEVPost, citing Cailian")],
        confidence="Medium",
    ),
    rec(
        "pudu-150m-2b-valuation-2026-12", "2026-12-30",
        "Service-robot maker Pudu announces about $150 million in new funding at a valuation above $2 billion",
        "The valuation counts the new money. Pudu says it will spend on new products, manufacturing and its supply chain. "
        "The release names no investors and does not say whether the total includes the RMB 608 million Series E+ reported on Dec 21, so the two should not be added together.",
        "Funding", "Pudu Robotics, via Robotics Tomorrow", "Primary", PUDU,
        ["china-scale"], ["funding", "pudu", "service-robots", "china"],
        [(PUDU, "Pudu release, reprinted by Robotics Tomorrow")],
    ),
    rec(
        "x-square-deep-robotics-quanxta-q1-2026-12", "2026-12-30",
        "X Square Robot and DEEP Robotics put an arm on a wheeled-leg robot so it can inspect power equipment and work the switches",
        "Quanxta Q1 finds its own way around a site, then opens cabinet doors, presses buttons and turns knobs when a remote operator tells it to. "
        "X Square supplies the robot model, DEEP Robotics the robot body and its movement control. "
        "The companies say it is in field tests at power sites and will be shown at CES in January. They gave no price, order or test results.",
        "Deployment", "ITHome (company release, Chinese)", "Primary", QUANXTA,
        ["china-scale", "industrial-deployments"], ["x-square-robot", "deep-robotics", "inspection", "quadruped", "energy", "china"],
        [(QUANXTA, "Company release, via ITHome (Chinese)"),
         ("https://x.com/XSquareRobot/status/2138490092620824918", "X Square Robot on X")],
        companies=["deep-robotics"],
    ),
    rec(
        "amap-abot-sim-0-2026-12", "2026-12-30",
        "Alibaba's map unit releases ABot-Sim 0, a robot simulator, with 3,520 free 3D objects",
        "Amap reports that an existing robot model, fine-tuned only on about 1,000 simulated runs per task, succeeded 91.67% of the time at stocking and picking from real supermarket shelves. "
        "On a harder two-handed job, adding simulated runs to 200 real ones raised success from 28.33% to 73.33%. "
        "The release also includes 34 editable indoor scenes. The tests are Amap's own, on two kinds of robot.",
        "Research", "arXiv", "Primary", ABOT,
        ["china-scale", "foundation-models"], ["simulation", "open-source", "alibaba", "amap", "china"],
        [(ABOT, "ABot-Sim 0 paper"),
         ("https://pandaily.com/amap-abot-sim-0-embodied-simulation-platform-3d-assets", "Pandaily")],
    ),
    rec(
        "pentagon-china-report-unitree-training-2026-12", "2026-12-29",
        "The Pentagon's yearly China report says the Chinese military uses Unitree robot dogs in training",
        "A photo caption on page 56 says the PLA \"has incorporated quadruped robots from the Chinese company Unitree Robotics into its training\"; the Pentagon added Unitree to its list of Chinese military companies in June. "
        "The report calls autonomous systems \"a particular area of focus for the PLA in 2025\", with examples that are drones and undersea craft. "
        "It says private Chinese companies made \"significant progress\" on humanoid robots, and that the PLA tried to buy AI models from firms such as DeepSeek and Alibaba.",
        "Policy", "U.S. Department of War", "Primary", CMPR + "#page=64",
        ["china-scale", "policy-momentum"], ["pla", "unitree", "defense", "quadruped", "china"],
        [(CMPR + "#page=64", "2026 China Military Power Report, printed page 56"),
         (CMPR + "#page=62", "The same report, printed pages 54 and 55"),
         ("https://defensescoop.com/2026/12/30/2026-china-military-power-report/", "DefenseScoop")],
        companies=["unitree"],
    ),
    rec(
        "jd-suqian-robot-control-centres-2026-12", "2026-12-29",
        "JD.com opens control centres in Suqian to run its robots, driverless vans and drones, and repeats its 3-million-robot target",
        "The centres in the Jiangsu city will monitor and dispatch the machines, and chief executive Sandy Xu announced them on Dec 29. "
        "Xu restated the five-year plan first reported in November: 3 million robots, 1 million driverless vans, 100,000 drones and about 80 robot-industry bases. "
        "For scale, factories worldwide installed about 603,000 industrial robots in 2025, by the International Federation of Robotics' count. JD did not say what it counts as a robot. It named no orders or suppliers.",
        "Deployment", "Sina Tech (Chinese)", "Secondary", JD,
        ["china-scale", "industrial-deployments"], ["jd", "logistics", "delivery-robots", "drones", "china"],
        [(JD, "Sina Tech (Chinese)"), (JD2, "Heavy Tech Asia")],
    ),
]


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

    pol = in_record(POL.read_text(), "hr8730-connected-vehicle-security-act", [
        ('"status": "Passed Senate"', '"status": "Signed"'),
        ("As of Dec 18 it awaits the President's signature.",
         "The President signed it on Dec 30, according to Reuters and Bloomberg. The vehicle ban starts Jan 1, 2027. Commerce must propose matching rules within 90 days and finish them within a year; vehicles over 10,000 pounds mostly have until the end of 2032."),
        ("Passing both chambers is not enactment until it is signed.",
         "Driving software that the existing rule does not reach has until model year 2030, and companies that have sold, built or run fleets of passenger vehicles in the U.S. for at least five years are exempt from the vehicle ban for model years before 2030."),
        ('"url": "https://landline.media/', f'"url": "{CVSA_NEWS}"\n      }},\n      {{\n        "url": "https://landline.media/'),
        ('"last_updated": "2026-12-18"', '"last_updated": "2026-12-31"'),
    ])
    json.loads(pol)
    POL.write_text(pol)

    cos = in_record(COS.read_text(), "unitree", [
        ("On 2026-06-08 the Pentagon added Unitree to its Section 1260H list of Chinese military companies.",
         "On 2026-06-08 the Pentagon added Unitree to its Section 1260H list of Chinese military companies; its December 2026 China report says the PLA uses Unitree quadrupeds in training."),
        ('"url": "https://www.wilmerhale.com/', f'"url": "{CMPR}#page=64"\n      }},\n      {{\n        "url": "https://www.wilmerhale.com/'),
        ('"last_updated": "2026-11-11"', '"last_updated": "2026-12-31"'),
    ])
    json.loads(cos)
    COS.write_text(cos)
    logging.info("news +%d (total %d)", len(added), len(news) + len(added))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()
