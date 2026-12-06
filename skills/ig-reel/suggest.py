#!/usr/bin/env python3
"""
suggest.py - Arabic hook rewrites from the hook patterns in hooks.json.

What it does: you give it the facts of your reel as slots (--slot key=value).
It fills every pattern whose slots you supplied, scores each result with
hookscore.py, and prints the best three next to your current hook.

What it does NOT do: invent facts. A number, a price or a stake you did not
give is never made up; a pattern with missing slots is listed as locked, with
the slots that would unlock it. It writes no new patterns. And the scores are
the same rule-based ones as hookscore.py. They measure whether a hook is
generic or weak. In tests on public Arabic Shorts and on the author's own
reels they did NOT predict views, so a higher score here means "less
generic by the rules", not "will get more views". Pick by your own ear and
check the retention graph.

Slots (pain-and wants a verb phrase, e.g. pain="تنفّذ الخطوات بإيدك"): output, success, other, same, capability, cost, viewer, pain, stake, habit, alt, fact,
n, things, result, k, tool, expensive, price, task, long, short.

Example:
  suggest.py --hook "كلود صار يكتب الفيديو ككود" \
    --slot subject=كلود --slot capability="يكتب الفيديو ككود" --slot cost="برنامج مونتاج" \
    --slot viewer="إذا بتعمل فيديوهات" --slot stake="ساعات مونتاج"
"""
import argparse, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("hookscore", os.path.join(HERE, "hookscore.py"))
hs = importlib.util.module_from_spec(spec)
sys.path.insert(0, os.path.join(HERE, "..", "_ar"))
spec.loader.exec_module(hs)

# (id, hooks.json pattern it follows, template, required slots, what it targets)
PATTERNS = [
    ("claim", 0, "{subject} صار {capability}، وبدون {cost}.", ["subject", "capability", "cost"], "SPECIFICITY"),
    ("if-then", 10, "{viewer}، هالريل بيوفر عليك {stake}.", ["viewer", "stake"], "ADDRESS+STAKES"),
    ("pain", 0, "تعبت من {pain}؟", ["pain"], "ADDRESS"),
    ("nobody", 3, "ما حدا بقلك إنّ {fact}.", ["fact"], "STAKES"),
    ("stop", 2, "وقف {habit}. اعمل {alt} بداله.", ["habit", "alt"], "FRONTLOAD"),
    ("numbered", 11, "{n} {things} {result}. رقم {k} هو اللي ما حدا بستخدمه.", ["n", "things", "result", "k"], "SPECIFICITY"),
    ("replace", 4, "{tool} حلّ مكان {expensive} بـ{price}.", ["tool", "expensive", "price"], "SPECIFICITY"),
    ("time", 5, "{task} كان ياخد {long}. هلأ {short}.", ["task", "long", "short"], "SPECIFICITY"),
]


# Patterns OBSERVED in top-viewed reels. Not validated: small samples, no test
# against views, and hookscore does not rank them well. They are listed first
# because the author asked for patterns taken from reels that did well.
# (id, template, required slots, evidence)
OBSERVED = [
    ("capability-shift", "{subject} صار {capability}.", ["subject", "capability"],
     "own page: 3 of the top 7 reels (2,932 / 2,467 / 1,217 views) open with 'Claude صار ...' (n=16); plus external @try_applyy reel, 14.2K views, caption opens 'الذكاء الاصطناعي صار يختصر علينا ساعات من التصميم والتعديل' (Gulf dialect, same صار+verb frame), read 2026-12-06; n=2 sources"),
    ("one-idea-full-output", "فكرة وحدة بس... و{subject} بيطلعلك {output} كامل.", ["subject", "output"],
     "own page: 1,572 views (4th of 16); plus external @try_applyy reel, 15.4K views, 'تخيل بـ Prompt واحد بس ... تحول صور منتجاتك إلى لوحة إعلانية احترافية' (same minimizer 'واحد بس' + big output), read 2026-12-06; n=2"),
    ("pain-and", "تعبت وإنت {pain}؟", ["pain"],
     "own page: 1,459 views (5th of 16); n=1"),
    ("why-same-idea", "لماذا {success} ويفشل {other} بنفس {same}؟", ["success", "other", "same"],
     "own page: 1,802 views (3rd of 16); external question-hook support: @ai_bilarabi reel, 103K views, opens 'ليه شركة مكوك في شارك تانك مصر بتقدم حاجة مختلفة عن الذكاء الاصطناعي المتعارف عليه؟' (Egyptian), read 2026-12-06; n=2"),
    ("tool-transform", "في {tool_type} بيحولك {input} لـ {output}.", ["tool_type", "input", "output"],
     "public Arabic reel by @bahira._abd_el, 133.2K views per viralanatomy.com (third-party); caption verified directly on the Instagram reel page 2026-12-06: 'موقع mapify بيحول اي ملف ل خريطه ذهنيه مفصله للمحاضره'; n=1"),
    ("how-to-n-steps", "كيف تسوي {result} بـ{n} خطوات بس.", ["result", "n"],
     "public reels: @ai_bilarabi, 80.2K views, 'ازاي تعمل stickers تستخدمها علي Whatsapp من خلال ChatGPT بخطوات سهلة جدا' (Egyptian), read 2026-12-06; plus the earlier 10.8K-views find; n=2"),
    ("nobody-talks", "ما حدا بيحكي عن {tool}.", ["tool"],
     "public Arabic AI reel, 1.2M views, contrarian opening (spoken line only partly legible in the transcript); n=1"),
    ("new-release-reaction", "{tool} لسه نازل، و{reaction}.", ["tool", "reaction"],
     "public @ai_bilarabi reel, 66.4K views, opens 'موديل جديد اسمه ElevenLabs v4 لسه نازل والصوت اللي بيطلعه فيه مشاعر بشكل مرعب' (new release + strong emotional reaction), read 2026-12-06; n=1"),
    ("define-term", "{term} معناها {definition}.", ["term", "definition"],
     "public collab reel @dina.hashish x @ai_bilarabi, 212K views, opens 'Prompt معناها انت طلبت إيه بالظبط من المنصة' (teach one term plainly, then steps), read 2026-12-06; n=1"),
]


def fill(tpl, slots):
    out = tpl
    for k, v in slots.items():
        out = out.replace("{" + k + "}", v)
    return out


def main():
    ap = argparse.ArgumentParser(description="Suggest up to 3 Arabic hook rewrites from your facts.")
    ap.add_argument("--hook", default="", help="your current hook, scored for comparison")
    ap.add_argument("--slot", action="append", default=[], help="key=value, repeatable")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    slots = {}
    for s in a.slot:
        if "=" not in s:
            ap.error("slot must be key=value: " + s)
        k, v = s.split("=", 1)
        slots[k.strip()] = v.strip()

    base = None
    if a.hook:
        r, o, v, f = hs.run(a.hook)
        base = {"hook": a.hook, "score": round(o, 1), "verdict": v,
                "weakest": min(hs.CHECKS, key=lambda c: r[c][0])}

    cands, locked = [], []
    for pid, _n, tpl, need, target in PATTERNS:
        miss = [k for k in need if k not in slots]
        if miss:
            locked.append({"pattern": pid, "needs": miss})
            continue
        text = fill(tpl, slots)
        r, o, v, f = hs.run(text)
        cands.append({"pattern": pid, "hook": text, "score": round(o, 1), "verdict": v,
                      "targets": target, "flags": f})
    cands.sort(key=lambda c: -c["score"])
    obs = []
    for pid, tpl, need, ev in OBSERVED:
        miss = [k for k in need if k not in slots]
        if miss:
            locked.append({"pattern": pid, "needs": miss})
            continue
        text = fill(tpl, slots)
        r, o, v, f = hs.run(text)
        obs.append({"pattern": pid, "hook": text, "score": round(o, 1), "verdict": v,
                    "label": "observed from top reels, not validated", "evidence": ev, "flags": f})
    top = (obs + cands)[:3]
    out = {"current": base, "suggestions": top, "locked": locked,
           "note": "Observed patterns come from a few top reels and are not validated. Scores are rule-based and did not predict views in our tests."}
    if a.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return
    if base:
        print(f"الحالي: {base['hook']}\n  {base['score']} {base['verdict']} (أضعف نقطة: {base['weakest']})\n")
    if not top:
        print("ما في صيغة جاهزة بالمعلومات اللي عطيتها. أعطني slots أكتر.")
    for i, c in enumerate(top, 1):
        if "label" in c:
            print(f"{i}) {c['hook']}\n   {c['score']} {c['verdict']}  [{c['pattern']}] مأخوذ من ريلز ناجحة، غير مُتحقَّق منه\n   الدليل: {c['evidence']}")
        else:
            print(f"{i}) {c['hook']}\n   {c['score']} {c['verdict']}  [{c['pattern']}: {c['targets']}]  من قواعد hooks.json")
    if locked:
        print("\nمقفلة (ناقصها):")
        for l in locked:
            print(f"  {l['pattern']}: {', '.join(l['needs'])}")
    print("\nتنبيه: الدرجات قواعد نصية، ما تنبأت بالمشاهدات بالاختبارات. اختار بأذنك وراجع الاحتفاظ.")


if __name__ == "__main__":
    main()
