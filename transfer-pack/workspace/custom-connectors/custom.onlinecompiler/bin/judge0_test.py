#!/usr/bin/env python3
"""Test OnlineCompiler.io Judge0-compatible endpoint the way NPCT::OJ calls it.

Submits base64 payloads with X-Auth-Token and polls by token, mirroring
project/judge/judging/judge0_client.py in NPCT-OJ-Portable.
"""
import base64
import json
import sys
import time
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://api.onlinecompiler.io/api/judge0"
PROVIDER = "custom.onlinecompiler"
HOST = "api.onlinecompiler.io"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


OPENER = urllib.request.build_opener(urllib.request.ProxyHandler(), NoRedirect())


def b64(s):
    return base64.b64encode((s or "").encode()).decode()


def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        BASE + path, data=data, method=method,
        headers={"Content-Type": "application/json"},
    )
    add_surrogate_to_request(req, PROVIDER, allowed_hosts=[HOST])
    with OPENER.open(req, timeout=30) as resp:
        return read_json_response(resp)


def judge(name, language_id, source, stdin, expected, cpu=2.0):
    payload = {
        "source_code": b64(source),
        "language_id": language_id,
        "stdin": b64(stdin),
        "expected_output": b64(expected),
        "cpu_time_limit": cpu,
        "wall_time_limit": min(cpu * 2 + 2, 20),
        "memory_limit": 262144,
    }
    start = time.time()
    sub = call("POST", "/submissions?base64_encoded=true", payload)
    token = sub.get("token")
    result = {}
    for _ in range(60):
        result = call("GET", f"/submissions/{token}?base64_encoded=true")
        if result.get("status", {}).get("id", 0) > 2:
            break
        time.sleep(0.5)
    elapsed = round(time.time() - start, 2)
    status = result.get("status", {})
    print(json.dumps({
        "case": name,
        "status_id": status.get("id"),
        "status": status.get("description"),
        "time": result.get("time"),
        "memory_kb": result.get("memory"),
        "wall_seconds": elapsed,
    }, ensure_ascii=False))
    return status.get("id")


def main():
    cpp_ac = "#include <bits/stdc++.h>\nusing namespace std;\nint main(){long long a,b;if(!(cin>>a>>b))return 0;cout<<a+b;}"
    py_ac = "a,b=map(int,input().split());print(a+b)"
    results = {}
    results["cpp_ac"] = judge("C++ AC (54)", 54, cpp_ac, "2 3", "5")
    results["cpp_wa"] = judge("C++ WA (54)", 54, cpp_ac, "2 3", "6")
    results["cpp_ce"] = judge("C++ CE (54)", 54, "int main( { syntax error", "", "")
    results["cpp_tle"] = judge("C++ TLE (54)", 54,
                                "#include <bits/stdc++.h>\nint main(){while(true){}}",
                                "", "", cpu=1.0)
    results["py_ac"] = judge("Python AC (71)", 71, py_ac, "10 20", "30")
    results["py_wa"] = judge("Python WA (71)", 71, py_ac, "10 20", "31")
    results["py_ce"] = judge("Python syntax error (71)", 71, "def broken(:", "", "")
    results["py_tle"] = judge("Python TLE (71)", 71, "while True: pass", "", "", cpu=1.0)
    print("SUMMARY", json.dumps(results))


if __name__ == "__main__":
    main()
