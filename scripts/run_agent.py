#!/usr/bin/env python3
"""
run_agent.py — سكربت تشغيل الوكلاء وقراءة تعليماتهم وحفظ المخرجات.

الاستخدام:
    python scripts/run_agent.py --agent ceo --task "حدد هدف مشروع إعلان Boost"
    python scripts/run_agent.py --agent scriptwriter --task "اكتب 3 مشاهد"
    python scripts/run_agent.py --all --project "boost-ads"

يقرأ تعليمات الوكيل من agents/<name>.md
ويحفظ المخرجات في reports/standup-YYYY-MM-DD.md
"""

import argparse
import datetime
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
AGENTS_DIR = BASE / "agents"
REPORTS_DIR = BASE / "reports"

AGENTS = ["ceo", "researcher", "scriptwriter", "producer", "publisher", "governance"]


def read_agent(name: str) -> str:
    path = AGENTS_DIR / f"{name}.md"
    if not path.exists():
        raise FileNotFoundError(f"Agent file not found: {path}")
    return path.read_text(encoding="utf-8")


def save_output(agent: str, task: str, output: str) -> pathlib.Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    report = REPORTS_DIR / f"standup-{today}.md"
    entry = (
        f"\n## {datetime.datetime.now().isoformat(timespec='minutes')} — {agent}\n"
        f"- المهمة: {task}\n"
        f"- المخرجات:\n{output}\n"
    )
    with open(report, "a", encoding="utf-8") as f:
        if not report.exists() or report.stat().st_size == 0:
            f.write(f"# Standup — {today}\n")
        f.write(entry)
    return report


def run_agent(name: str, task: str) -> str:
    instructions = read_agent(name)
    # هنا مكان ربط الوكيل الفعلي (LLM / أداة توليد).
    # النسخة الحالية تسجّل المهمة والتعليمات كمرجع، ولا تولّد محتوى تلقائياً.
    output = (
        f"[تشغيل تجريبي] تمت قراءة تعليمات {name} ({len(instructions)} حرف).\n"
        f"المهمة: {task}\n"
        "الخطوة التالية: نفّذ المهمة حسب التعليمات، ثم احفظ النتيجة عبر save_output()."
    )
    report = save_output(name, task, output)
    return f"تم تشغيل {name}. حُفظ في: {report}"


def main() -> None:
    parser = argparse.ArgumentParser(description="تشغيل وكلاء ai-content-agency")
    parser.add_argument("--agent", choices=AGENTS, help="اسم الوكيل")
    parser.add_argument("--task", default="", help="وصف المهمة")
    parser.add_argument("--all", action="store_true", help="تشغيل كل الوكلاء بالترتيب")
    parser.add_argument("--project", default="", help="اسم المشروع")
    args = parser.parse_args()

    task = args.task or f"مشروع: {args.project}" if args.project else "مهمة عامة"

    if args.all:
        for name in AGENTS:
            print(run_agent(name, task))
    elif args.agent:
        print(run_agent(args.agent, task))
    else:
        parser.error("حدد --agent أو --all")


if __name__ == "__main__":
    main()
