#!/usr/bin/env python3
"""刷新 CF OAuth token 并同步给 notepad（cron 每 10 分钟跑一次）。
先执行 cf 命令触发自动刷新，再把最新 oauth_token 写到 notepad_mcp/.cf_token.txt（600）。"""
import json
import pathlib
import os
import subprocess

CF = "/home/zhouzhou/.local/bin/cf"
CFG = pathlib.Path("/home/zhouzhou/.config/cloudflare/config/notepad-recovery.json")
OUT = pathlib.Path("/home/zhouzhou/mcp_Client/notepad_mcp/.cf_token.txt")

subprocess.run([CF, "d1", "list", "--profile", "notepad-recovery"], capture_output=True, timeout=90)
tok = json.loads(CFG.read_text()).get("oauth_token", "").strip()
if tok:
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text(tok + "\n")
    os.chmod(tmp, 0o600)
    tmp.replace(OUT)
