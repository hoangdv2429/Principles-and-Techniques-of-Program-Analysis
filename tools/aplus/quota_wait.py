"""Chờ hạn mức Plus cho batch_run.sh, dùng lại logic của tools/overnight/gen.py.

python3 quota_wait.py LABEL QEV_TSV          : chờ nếu khung 5h >= 90% hoặc tuần >= 97% (như gen.py)
python3 quota_wait.py LABEL QEV_TSV --after-fail : một stage master-ba vừa lỗi; nếu do hạn mức thì chờ đến giờ reset
"""
import os, sys, time
sys.path.insert(0, os.path.expanduser("~/work/tools/overnight"))
import gen  # noqa: E402

label, qev = sys.argv[1], sys.argv[2]
if "--after-fail" in sys.argv:
    rl = gen.latest_rl()
    full = rl and any((w or {}).get("used_percent", 0) >= 99 for w in (rl.get("primary"), rl.get("secondary")))
    if full or rl is None:  # rl rỗng: phiên bị chặn không trả rate_limits -> coi như hạn mức
        until = gen.reset_wait_until(rl)
        gen.tsv(qev, [gen.now(), label, "*", f"masterba_fail -> wait_until "
                      f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(until))}", 0, "", ""],
                ["time", "label", "instance_id", "kind", "round", "primary", "secondary"])
        print(f"quota: chờ đến {time.ctime(until)}", flush=True)
        while time.time() < until:
            time.sleep(60)
else:
    gen.throttle(label, qev, 90, 97)
