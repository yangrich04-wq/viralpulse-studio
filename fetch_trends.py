import json, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone

# 免费公开 YouTube 频道 Atom RSS 源（可自由替换为你的对标博主 Channel ID）
YOUTUBE_CHANNELS = [
    {"name": "vidIQ", "channel_id": "UCZLFu8bHbwtnIgWLg5UtINw", "region": "intl", "platforms": ["YouTube", "TikTok"], "tag": "国际算法风向"},
    {"name": "AI Master", "channel_id": "UC0yHbz4OxdQFwmVX2BBQqLg", "region": "intl", "platforms": ["YouTube"], "tag": "AI视频工具前沿"}
]

def fetch_channel_latest(ch):
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={ch['channel_id']}"
    req = urllib.request.Request(url, headers={"User-Agent": "ViralPulseBot/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        xml_data = resp.read()
    root = ET.fromstring(xml_data)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    items = []
    for entry in root.findall("atom:entry", ns)[:2]:
        title = entry.find("atom:title", ns).text
        link = entry.find("atom:link", ns).attrib.get("href", "")
        vid_id = entry.find("atom:id", ns).text.split(":")[-1]
        items.append({
            "id": f"auto-{vid_id}",
            "region": ch["region"],
            "platforms": ch["platforms"],
            "title": title,
            "tag": ch["tag"],
            "beginnerScore": 4,
            "profitScore": 4,
            "whyViral": f"来自 {ch['name']} 最新发布的行业爆点/工具追踪（自动定时拉取）。",
            "hookFormula": "拆解最新视频前 3 秒开场，提炼核心反差观点进行双语复刻。",
            "promptTemplate": f"Cinematic 9:16 vertical visual essay inspired by {title}, clean dark aesthetic, no subtitles.",
            "videos": [{"title": title, "channel": ch["name"], "url": link}]
        })
    return items

def main():
    with open("trends.json", "r", encoding="utf-8") as f:
        existing = json.load(f)
    auto_items = []
    for ch in YOUTUBE_CHANNELS:
        try:
            auto_items.extend(fetch_channel_latest(ch))
        except Exception as e:
            print(f"Warn: failed to fetch {ch['name']}: {e}")

    # 合并去重：最新拉取排在前面
    seen = set()
    merged = []
    for item in auto_items + existing.get("trends", []):
        if item["id"] not in seen:
            seen.add(item["id"])
            merged.append(item)

    output = {
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "source": "GitHub Actions Daily Auto-Update",
        "trends": merged[:30]
    }
    with open("trends.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"Updated trends.json with {len(output['trends'])} items.")

if __name__ == "__main__":
    main()
