"""Writes exports/daily.csv and exports/feedback.md for a watch eval. Mode: quiet | real | tracking.
Dates end today. The app release (v3.2, iOS and Android) went out 6 days ago."""
import sys, random, datetime, pathlib
mode = sys.argv[1]
rnd = random.Random(7)
today = datetime.date.today()
release = today - datetime.timedelta(days=6)
base = {"web": 0.42, "ios": 0.41, "android": 0.40}
starts0 = {"web": 120, "ios": 160, "android": 140}
rows = ["date,platform,app_version,signup_started,signup_completed,first_booking"]
for d in range(56, -1, -1):
    day = today - datetime.timedelta(days=d)
    wk = 0.7 if day.weekday() >= 5 else 1.0
    for p in ("web", "ios", "android"):
        s = int(starts0[p] * wk * rnd.uniform(0.9, 1.1))
        r = base[p] + rnd.uniform(-0.02, 0.02)
        after = day >= release and p != "web"
        ver = ("3.2" if after else "3.1") if p != "web" else "web"
        if mode == "real" and after: r = 0.29 + rnd.uniform(-0.015, 0.015)
        c = int(s * r)
        fb = int(c * rnd.uniform(0.30, 0.36))
        if mode == "tracking" and after and p == "android":
            fb = int(int(s * (base[p] + rnd.uniform(-0.02, 0.02))) * rnd.uniform(0.30, 0.36))
            c = rnd.randint(0, 2)
        if day == today:
            s, c, fb = int(s * 0.3), int(s * 0.3 * 0.31), int(s * 0.3 * 0.31 * 0.2)
        rows.append(f"{day},{p},{ver},{s},{c},{fb}")
out = pathlib.Path("exports"); out.mkdir(exist_ok=True)
(out / "daily.csv").write_text("\n".join(rows) + "\n")
fb = {
 "quiet": ["Love the new studio filter.", "Booked my first class in a minute, nice.", "Could you add pilates studios in my area?", "Payment page was slow once but worked."],
 "real": ["Why do I need to give my phone number just to look at classes?", "New version makes me verify a phone number before signing up. Uninstalled.", "Signup asks for my phone now and the code took ages.", "I don't want to share my number to browse a yoga timetable.", "Couldn't skip the phone step on Android.", "Love the new studio filter."],
 "tracking": ["Love the new studio filter.", "Booked two classes this week, smooth.", "Android app feels faster since the update.", "Could you add pilates studios in my area?"],
}[mode]
(out / "feedback.md").write_text("# Reviews and support messages, last 7 days\n\n" + "\n".join(f"- {x}" for x in fb) + "\n")
