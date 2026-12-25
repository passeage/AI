# -*- coding: utf-8 -*-
"""Verified Windows desktop control driver via Codex @oai/cua-repl MCP stdio.

Exposes cua.desktop: getScreenshot / click / move / drag / scroll / pressKey /
typeText / paste. Used by WorkBuddy to operate Blender 5.0 GUI and other Windows apps.

Usage:
  python cua_driver.py --steps steps.json --out-dir evidence --log logs/cua.jsonl
steps.json: [{"name":"shot_before","code":"await cua.desktop.getScreenshot();"}, ...]
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone

CUA = r"D:\WindowsApps\OpenAI.Codex_26.1218.6710.0_x64__2p2nqsd0c76g0\app\resources\cua_node\bin"
NODE = os.path.join(CUA, "node.exe")
LAUNCHER = os.path.join(CUA, "node_modules", "@oai", "cua-repl", "bin", "cua-repl.mjs")


def build_env():
    env = os.environ.copy()
    env["CUA_REPL_NODE_REPL_PATH"] = os.path.join(CUA, "node_repl.exe")
    env["CUA_REPL_ENABLED_SURFACES"] = "computer"
    env["OAI_SKY_WINDOWS_API"] = "windows_desktop"
    env["NODE_REPL_NODE_MODULE_DIRS"] = os.path.join(CUA, "node_modules")
    env["NODE_REPL_TRUSTED_CODE_PATHS"] = os.path.join(CUA, "node_modules")
    env["NODE_REPL_TRUSTED_RPC_ENABLED"] = "1"
    env["NODE_REPL_LAZY_TRUSTED_WORKER"] = "1"
    return env


class CuaSession:
    def __init__(self, out_dir, log_path):
        self.out_dir = out_dir
        self.log_path = log_path
        os.makedirs(out_dir, exist_ok=True)
        os.makedirs(os.path.dirname(log_path), exist_ok=True)
        self.proc = subprocess.Popen([NODE, LAUNCHER], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                     env=build_env(), text=True, encoding="utf-8",
                                     errors="replace", bufsize=1)
        self.lines = []
        self.lock = threading.Lock()
        self.rid = 0
        threading.Thread(target=self._reader, daemon=True).start()
        threading.Thread(target=self._err_reader, daemon=True).start()
        self._request("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                     "clientInfo": {"name": "workbuddy-desktop-control", "version": "1.0"}})
        self._notify("notifications/initialized", {})

    def _reader(self):
        for line in self.proc.stdout:
            with self.lock:
                self.lines.append(line)
            sys.stdout.write("[CUA_STDOUT] len=%d\n" % len(line))
            sys.stdout.flush()

    def _err_reader(self):
        for line in self.proc.stderr:
            sys.stderr.write("[CUA_STDERR] %s\n" % line.strip()[:400])
            sys.stderr.flush()

    def _send(self, obj):
        self.proc.stdin.write(json.dumps(obj, ensure_ascii=False) + "\n")
        self.proc.stdin.flush()

    def _notify(self, method, params):
        self._send({"jsonrpc": "2.0", "method": method, "params": params})

    def _request(self, method, params, timeout=90):
        self.rid += 1
        rid = self.rid
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
        t0 = time.time()
        while time.time() - t0 < timeout:
            with self.lock:
                snapshot = list(self.lines)
                self.lines = []
            for line in snapshot:
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                if d.get("id") == rid:
                    return d
            time.sleep(0.15)
        raise TimeoutError("MCP request %s id=%d timed out" % (method, rid))

    def js(self, code, name, timeout=90):
        """Run one JS snippet inside persistent cua_repl; save any screenshot image."""
        resp = self._request("tools/call", {"name": "js", "arguments": {"code": code}}, timeout=timeout)
        out = {"name": name, "code": code, "ts": datetime.now(timezone.utc).isoformat(),
               "is_error": resp.get("result", {}).get("isError", False),
               "images": [], "text": ""}
        for item in resp.get("result", {}).get("content", []):
            if item.get("type") == "image":
                data = base64.b64decode(item["data"])
                path = os.path.join(self.out_dir, "%s.png" % name)
                with open(path, "wb") as f:
                    f.write(data)
                out["images"].append({"path": path, "bytes": len(data),
                                      "mimeType": item.get("mimeType")})
            elif item.get("type") == "text":
                out["text"] += item.get("text", "")[:4000]
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(out, ensure_ascii=False) + "\n")
        print("STEP %-24s err=%s images=%d text_head=%s" %
              (name, out["is_error"], len(out["images"]), out["text"][:180].replace("\n", " ")), flush=True)
        return out

    def close(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=5)
        except Exception:
            self.proc.kill()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--log", required=True)
    opt = ap.parse_args()
    steps = json.load(open(opt.steps, encoding="utf-8"))
    sess = CuaSession(opt.out_dir, opt.log)
    try:
        # Required first invocation: exactly one cua.getState() call
        sess.js("await cua.getState();", "00_init_getState")
        for i, st in enumerate(steps):
            sess.js(st["code"], st["name"], timeout=st.get("timeout", 90))
    finally:
        sess.close()
    print("CUA_SESSION_DONE", flush=True)


if __name__ == "__main__":
    main()
