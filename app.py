import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent

# 允许从根目录提供 PPT 和视频文件的下载
@app.route('/<path:filename>')
def download_file(filename):
    # 如果请求的是 index.html，则让 Flask 处理它
    if filename == "index.html":
        return render_template("index.html", groups=_build_groups_with_member_ai_work())
    return send_from_directory(os.getcwd(), filename)

# ========================================================
# 小组数据配置区
# ========================================================
# 您可以在这里修改每个小组的具体内容。
# ppt_url: 放入您的 PPT 文件链接（可以是本地 static 文件夹路径，也可以是网盘链接）
# video_url: 放入您的视频文件链接
# description: 每个小组独特的简介文字
# ========================================================

groups = [
    {
        'id': 1,
        'name': '第 1 小组 / Group 1',
        'culture_ppt': 'FE_1001_Group1_culture.pptx',
        'ai_part': '#',
        'description': 'Addressing Ecological Challenges Through the Unity of Heaven and Humanity',
        'work_intro': """Group 1: Understanding Chinese Civilization from the Perspective of Global Civilizational Mutual Learning

What if ancient ecological wisdom could help solve today's environmental crisis? Our project explores two spiritual cores of Chinese civilization: Tian Ren He Yi (天人合一), the unity of humans and nature, and Dao Fa Zi Ran (道法自然), following nature's natural order. Through cross-civilizational comparison with Indian and Indigenous traditions, historical exchanges along the Silk Road, and connections to modern challenges like climate change (SDG 13, SDG 15), we demonstrate how these philosophies offer a sustainable path forward. Powered by AI visualization, this presentation shows that harmony between humanity and nature is not just ancient wisdom, it's a blueprint for global cooperation.""",
        'members': ['Laxmi KHATRI', 'MIRNA KHATRI', 'KU Yupin', 'Andrea Isabelle ANDRADE (Andie)', '张亦乐 Letitia']
    },
    {
        'id': 2,
        'name': '第 2 小组 / Group 2',
        'culture_ppt': 'FE_1001_Group2_culture.pptx',
        'ai_part': 'FE_1001_Group2_tech.mp4',
        'description': '聚焦大唐盛世的包容精神。 / Focusing on the inclusive spirit of the Tang Dynasty.',
        'work_intro': """Group 2: Harmony Without Uniformity × Human Civilization

From the murals of Dunhuang and the Silk Road caravans to AI-generated digital humans, global media, and environmental action, civilizations continue to evolve across time and technology. Though cultures differ in language, belief, and expression, humanity has always searched for connection, understanding, and coexistence. Through AI-powered visual storytelling, our project explores how diverse civilizations can remain different — yet move forward together.""",
        'members': ['张怡涵 Shelly', '杜一诺 Morgan', '吴佩玲 Rita', '钟致嘉 Luka', '张幽 uu']
    },
    {
        'id': 3,
        'name': '第 3 小组 / Group 3',
        'culture_ppt': 'FE_1001_Group3_tech_culture.pptx',
        'ai_part': 'FE_1001_Group3_tech.pptx',
        'description': '探讨儒家思想在21世纪的普世价值。 / Discussing the universal value of Confucianism in the 21st century.',
        'work_intro': """Group 3: Can an ancient Chinese philosophy of order and harmony still guide a world fractured by division, polarization, and fragmentation?

Rooted in China's millennia-old li-yue (ritual and music) tradition—where ritual structures order and music fosters unity—our project explores how this core Chinese concept shaped Chinese civilization and resonates with global ideals of balance, community, and collective flourishing. Using See Dance 2.0, an AI-powered tool for visual storytelling and cross-cultural simulation, we bring this ancient wisdom to life through interactive narratives, dynamic case studies, and immersive dialogue. From ritual as social architecture to music as emotional resonance, See Dance helps us bridge East and West, transforming classical philosophy into a living, shareable vision of human flourishing—one where order and harmony are not relics, but remedies.""",
        'members': ['董楚卿 Christina', '何一方 Kevin', '张思遥 siyao', '梁凯杰 Jacky', '叶家瑜 shelly', '熊茹雪 loria']
    },
    {
        'id': 4,
        'name': '第 4 小组 / Group 4',
        'culture_ppt': '#',
        'ai_part': '#',
        'description': 'AI 技术如何重塑艺术创作的边界。 / How AI technology reshapes the boundaries of artistic creation.',
        'work_intro': """Group 4: “Upholding Integrity and Innovation” (守正创新)

The concept of “upholding integrity and innovation” (守正创新), rooted in the synergy of constancy and change, contrasts with the Western opposition between tradition and modernity by embodying organic harmony. Historically, it guided reformers from Wei Yuan to Zhang Zhidong and even Matteo Ricci in adapting orthodoxy to new contexts. Today, it evolves into “upholding foundational tenets while breaking new ground,” reflected in the integration of Marxism with Chinese culture and the vision of a shared future. This dynamic balance addresses global crises of identity fragmentation and technological disruption.""",
        'members': ['陈思羽 Queenie', 'XU Nancy', '王一淳 Wang Yichun', '陈昕言 Iris', '励宗译 Eggy', '张苏寒', '王梓彤 Zitong']
    },
    {
        'id': 5,
        'name': '第 5 小组 / Group 5',
        'culture_ppt': 'FE_1001_Group5_culture.pptx',
        'ai_part': 'FE_1001_Group5_tech.pptx',
        'description': '地理大发现时代的全球视野再思考。 / Rethinking the global perspective of the Age of Discovery.',
        'work_intro': """Group 5: The Doctrine of the Mean in Global Civilizational Exchange

Can an ancient philosophy of balance still guide a world shaped by conflict, inequality, and rapid change? Powered by n8n and multimedia storytelling, our project explores how The Doctrine of the Mean shaped Chinese civilization and connected with the Golden Mean and the Buddhist Middle Way across cultures. Through interactive AI-generated videos, personality tests, and real-world case studies, we reveal how this ancient philosophy still offers practical wisdom for sustainability, justice, and global cooperation in the modern world.""",
        'members': ['韩佳谕 Molinda', '陈果 Chloe', '苗欣雨 Mia', '李宣怡 hanghang', '王振宇 crystal']
    },
    {
        'id': 6,
        'name': '第 6 小组 / Group 6',
        'culture_ppt': 'FE_1001_Group6_culture.pptx',
        'ai_part': 'FE_1001_Group6_tech.pptx',
        'description': '看沟通媒介如何改变人类认知。 / How communication media change human cognition.',
        'work_intro': """Group 6: Kindness and Thought — A Dialogue Between Confucius and Socrates in the AI Age

Can ancient wisdom still guide humanity in an age shaped by algorithms and digital technology? Powered by LivePortrait and ComfyUI, our group project brings Confucius and Socrates into a new civilizational dialogue through AI-generated digital humans. By comparing Confucian “Ren” with Socratic questioning, we explore how benevolence, moral responsibility, self-examination, and rational reflection can help civilizations endure, communicate, and renew themselves across time. From the Silk Road to the digital age, our project shows that technology should not replace traditional civilization, but become a new bridge for mutual learning, ethical care, and global understanding.""",
        'members': ['林豪辰 Lin HaoChen', '樊屹达 Fan Yida', '陈之博 Karl.Raysond', '杨盛钦 YangShengqin', '来璋森 charles']
    },
    {
        'id': 7,
        'name': '第 7 小组 / Group 7',
        'culture_ppt': 'FE_1001_Group7_culture.pptx',
        'ai_part': 'FE_1001_Group7_tech.pptx',
        'description': '可持续发展与东方建筑美学的有机结合。 / The organic combination of sustainable development and Eastern architectural aesthetics.',
        'work_intro': """Group 7: “Rectifying and Improving” (修齐治平)

The concept of “rectifying and improving” (修齐治平), originating from Han Yu, contrasts with Greek rationality and Hebrew transcendence by embodying Chinese organic integrity. Historically, it guided scholar-officials from Han Yu to Xu Guangqi and even missionaries like Matteo Ricci within China’s governance framework. Today, it evolves into “leaving no one behind,” reflected in common prosperity and a shared future for mankind. This holistic, relation-based governance complements other civilizations and addresses global crises. Modern AI tools, such as Coze-created debate agents between Socrates and Confucius, further present these ideas digitally.""",
        'members': ['刘悦 Elaine', '宋雨蒙 Teresa', '杜耀宸 Alex', '吕若冰 Nichole', '原子懿 Tony Stark']
    },
    {
        'id': 8,
        'name': '第 8 小组 / Group 8',
        'culture_ppt': 'FE_1001_Group8_culture.pptx',
        'ai_part': 'FE_1001_Group8_tech.pptx',
        'description': '传统社交礼仪 in 数字化社交中的演变。 / The evolution of traditional social etiquette in digital social networking.',
        'work_intro': """Group 8: The World Belongs to All: Tian Xia Wei Gong — A 2,500-Year Blueprint for Tomorrow's World

What if ancient Chinese wisdom could solve the crises of our time? Powered by OpenClaw, our group project journeys from Confucius's "Book of Rites" through Sun Yat-sen's revolution to the modern "Community with Shared Future." Discover how the ancient ideal of "Tian Xia Wei Gong "universal care, shared prosperity, and meritocratic governance offers bold answers to climate change, pandemics, and global inequality. The future of cooperation is written in the past.""",
        'members': ['石众玉 stone', '李少杰 Lee', '赵浩同 Garfield', '赵文凯 Casy', '吴承博 Michal', '黄冠举 Stan Lee']
    },
    {
        'id': 9,
        'name': '第 9 小组 / Group 9',
        'culture_ppt': 'FE_1001_Group9_culture.pptx',
        'ai_part': 'FE_1001_Group9_tech.pptx',
        'description': '从“天人合一”看全球环境保护。 / Global environmental protection from the perspective of "Unity of Heaven and Man".',
        'work_intro': """Group 9: “Sheng Sheng Bu Xi” 生生不息

Rooted in endless vitality and continuous growth, the idea of “Sheng Sheng Bu Xi” (Life Everlasting) is like a great river that runs without interruption from its source to the sea. Unlike civilizations that rise and fall in cycles, it carries forward traditions while embracing change, maintaining steady evolution over thousands of years. It thrives through dialogue and exchange with other civilizations, absorbing wisdom without losing its roots. Today, this spirit of sustained renewal guides modern innovation, providing steady values and dynamic energy for technological development, global cooperation, and the long-term progress of humanity.""",
        'members': ['BAZARBAYEV ANSAR (Ansar)', '姜蕴珈 Peggy', '连吉儿 Jillian', 'Palina SAKAVA (Polina)']
    },
    {
        'id': 10,
        'name': '第 10 小组 / Group 10',
        'culture_ppt': 'FE_1001_Group10_culture.pptx',
        'ai_part': '#',
        'description': '中国传统乐器与西洋交响乐的跨时空协奏。 / Cross-temporal concerto of traditional Chinese instruments and Western symphony.',
        'work_intro': """Group 10: “Yi and Li Debate (义利之辨)”

How should businesses and individuals balance profit with moral responsibility? Rooted in the ancient Confucian concept of Yi (righteousness) and Li (interest), our project explores how Chinese civilization's core wisdom addresses one of today's most pressing ethical tensions. Through AI-generated visual narratives and cross-cultural comparison (China, US, UK), we show that the Yi-Li debate is not a choice between two opposites, but a dynamic balance. From corporate layoffs to ESG investing, from Confucius to Adam Smith, our project reveals that modern global governance is moving from "profit-only" to "ethical balance" and ancient Chinese thought lights the way.""",
        'members': ['叶雨彤 Ye zi', '乔瀚祺 Joe', '冯舒然 Sunny', '钟蕴程 Koko', '姜志恒 Jiang']
    }
]

def _slug(text: str) -> str:
    if not text:
        return ""
    return re.sub(r"[^0-9a-zA-Z\u4e00-\u9fff]+", "", text).lower()


def _member_name_variants(member_name: str) -> List[str]:
    raw = (member_name or "").strip()
    if not raw:
        return []

    parts = [raw]
    if "(" in raw and ")" in raw:
        parts.append(re.sub(r"\(.*?\)", "", raw).strip())
    if " " in raw:
        parts.append(" ".join([p for p in raw.split() if p]))
        parts.extend([p for p in raw.split() if p])

    english_words = re.findall(r"[A-Za-z]+", raw)
    if english_words:
        parts.append(" ".join(english_words))
        parts.extend(english_words)

    chinese_words = re.findall(r"[\u4e00-\u9fff]+", raw)
    if chinese_words:
        parts.append("".join(chinese_words))
        parts.extend(chinese_words)

    variants = []
    seen = set()
    for item in parts:
        s = _slug(item)
        if s and s not in seen:
            variants.append(s)
            seen.add(s)

    return variants


def _pick_best_ai_work(paths: List[Path]) -> Optional[Path]:
    if not paths:
        return None

    def score(p: Path) -> Tuple[int, int]:
        name = p.name.lower()
        is_ai = 1 if ("_ai" in name or " ai" in name or "ai." in name or "ai_" in name) else 0
        is_pdf = 1 if p.suffix.lower() == ".pdf" else 0
        return (is_ai * 10 + is_pdf * 2, -len(name))

    return sorted(paths, key=score, reverse=True)[0]


def _is_ai_hint(name: str) -> bool:
    lowered = (name or "").lower()
    return "_ai" in lowered or " ai" in lowered or lowered.endswith("ai.pdf") or lowered.endswith("ai.pptx") or "ai_" in lowered


def _collect_group_work_files() -> Dict[int, List[Path]]:
    group_dirs: Dict[int, List[Path]] = {}
    for entry in BASE_DIR.iterdir():
        if not entry.is_dir():
            continue
        match = re.match(r"^group(\d+)_assignment", entry.name, flags=re.IGNORECASE)
        if not match:
            continue
        group_id = int(match.group(1))
        group_dirs.setdefault(group_id, []).append(entry)

    group_files: Dict[int, List[Path]] = {gid: [] for gid in group_dirs}
    for gid, dirs in group_dirs.items():
        for root in dirs:
            for p in root.rglob("*"):
                if p.is_file() and p.suffix.lower() in {".ppt", ".pptx", ".pdf", ".mp4"}:
                    group_files[gid].append(p)
    return group_files


MEMBER_DIR_HINTS: Dict[Tuple[int, str], str] = {
    (2, "张怡涵 Shelly"): "Zhang Yihan _Assignment2",
    (3, "叶家瑜 shelly"): "Ye Jiayu Assignmnet2",
    (3, "张思遥 siyao"): "寮犳€濋仴_Assignmnet2",
    (3, "梁凯杰 Jacky"): "Liang Kaijie Assignment2",
    (3, "熊茹雪 loria"): "鐔婅尮闆猒Assignment2",
    (4, "陈思羽 Queenie"): "Chen Siyu _Assignment2",
    (4, "陈昕言 Iris"): "Chen Xinyan_Assignment2",
    (4, "张苏寒"): "Suhan Zhang_Assignment2",
    (4, "王梓彤 Zitong"): "Wang Zitong Assignment2",
    (5, "韩佳谕 Molinda"): "Han Jiayu_Assignment2",
    (5, "陈果 Chloe"): "闄堟灉_Assignment2",
    (5, "苗欣雨 Mia"): "鑻楁闆╛Assignment2",
    (5, "李宣怡 hanghang"): "鏉庡鎬Assignment2",
    (5, "王振宇 crystal"): "Wang zhenyu_Assignment2",
    (6, "林豪辰 Lin HaoChen"): "鏋楄豹杈癬Assignment2",
    (6, "杨盛钦 YangShengqin"): "Yang Shengqin_Assignment2",
    (6, "来璋森 charles"): "鏉ョ拫妫甠Assignment2",
    (7, "刘悦 Elaine"): "LiuYue _Assignment2",
    (7, "宋雨蒙 Teresa"): "Song Yumeng_Assignment2",
    (8, "石众玉 stone"): "鐭充紬鐜塤Assignment2",
    (8, "李少杰 Lee"): "鏉庡皯鏉癬Assignment2",
    (8, "赵浩同 Garfield"): "Haotong ZHAO_Assignment2",
    (8, "赵文凯 Casy"): "璧垫枃鎭篲Assignment2",
    (8, "吴承博 Michal"): "Wu Chengbo_Assignment2",
    (8, "黄冠举 Stan Lee"): "榛勫啝涓綺Assignment2",
    (9, "连吉儿 Jillian"): "杩炲悏鍎縚Assignment2",
    (10, "冯舒然 Sunny"): "鍐垝鐒禵Assignment2",
    (10, "钟蕴程 Koko"): "Zhong Yuncheng_Assignment2",
    (10, "姜志恒 Jiang"): "Jiang Zhiheng_Assignment2",
}


def _resolve_member_ai_work(group_id: int, member_name: str, files: List[Path]) -> Optional[str]:
    variants = [v for v in _member_name_variants(member_name) if len(v) >= 2]
    if not variants or not files:
        hint = MEMBER_DIR_HINTS.get((group_id, member_name))
        if hint and files:
            hint_key = _slug(hint)
            hinted = []
            for p in files:
                try:
                    rel = p.relative_to(BASE_DIR)
                    rel_key = "/".join(rel.parts)
                except ValueError:
                    rel_key = str(p)
                if hint_key and hint_key in _slug(rel_key):
                    hinted.append(p)
            picked = _pick_best_ai_work(hinted)
            if picked:
                try:
                    rel = picked.relative_to(BASE_DIR)
                except ValueError:
                    rel = picked
                return str(rel).replace("\\", "/")
        return None

    candidates: List[Tuple[Path, int]] = []
    for p in files:
        try:
            rel = p.relative_to(BASE_DIR)
            rel_key = "/".join(rel.parts)
        except ValueError:
            rel_key = str(p)

        key = _slug(rel_key) + _slug(p.stem)
        hits = 0
        for v in variants:
            if v and v in key:
                hits += 1
        if hits > 0:
            candidates.append((p, hits))

    if not candidates:
        hint = MEMBER_DIR_HINTS.get((group_id, member_name))
        if hint:
            hint_key = _slug(hint)
            hinted = []
            for p in files:
                try:
                    rel = p.relative_to(BASE_DIR)
                    rel_key = "/".join(rel.parts)
                except ValueError:
                    rel_key = str(p)
                if hint_key and hint_key in _slug(rel_key):
                    hinted.append(p)
            picked = _pick_best_ai_work(hinted)
            if picked:
                try:
                    rel = picked.relative_to(BASE_DIR)
                except ValueError:
                    rel = picked
                return str(rel).replace("\\", "/")
        return None

    def score(item: Tuple[Path, int]) -> Tuple[int, int, int]:
        p, hits = item
        name = p.name
        is_ai = 1 if _is_ai_hint(name) else 0
        is_pdf = 1 if p.suffix.lower() == ".pdf" else 0
        return (hits * 10 + is_ai * 6 + is_pdf * 2, -len(str(p)), -len(name))

    picked = sorted(candidates, key=score, reverse=True)[0][0]
    try:
        rel = picked.relative_to(BASE_DIR)
    except ValueError:
        rel = picked
    return str(rel).replace("\\", "/")


def _build_groups_with_member_ai_work() -> List[dict]:
    group_work_files = _collect_group_work_files()
    output: List[dict] = []
    for group in groups:
        group_id = int(group.get("id") or 0)
        files = group_work_files.get(group_id, [])
        members = group.get("members") or []
        enriched_members = []
        for member in members:
            name = str(member)
            enriched_members.append({
                "name": name,
                "ai_work": _resolve_member_ai_work(group_id, name, files) or ""
            })
        copied = dict(group)
        copied["members"] = enriched_members
        output.append(copied)
    return output


@app.route('/')
def index():
    return render_template('index.html', groups=_build_groups_with_member_ai_work())

if __name__ == '__main__':
    # 注意：如果您的电脑上 python 命令无效，请尝试使用 py 或 python3
    app.run(debug=True, port=5000)
