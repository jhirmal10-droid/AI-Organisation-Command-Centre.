#!/usr/bin/env python3
"""Dependency-free, cross-platform hardware profiling for adaptive AI runtime."""
from __future__ import annotations

import ctypes
import json
import os
import platform
import re
import subprocess
from pathlib import Path

def memory_gib():
    system = platform.system().lower()
    try:
        if system == "linux":
            text = Path("/proc/meminfo").read_text(encoding="ascii")
            match = re.search(r"^MemTotal:\\s+(\\d+)\\s+kB", text, re.M)
            if match:
                return round(int(match.group(1)) / 1024 / 1024, 1)
        elif system == "darwin":
            raw = subprocess.check_output(
                ["/usr/sbin/sysctl", "-n", "hw.memsize"],
                text=True, timeout=3, stderr=subprocess.DEVNULL,
            ).strip()
            return round(int(raw) / 1024**3, 1)
        elif system == "windows":
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]
            status = MEMORYSTATUSEX()
            status.dwLength = ctypes.sizeof(status)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return round(status.ullTotalPhys / 1024**3, 1)
    except (OSError, ValueError, subprocess.SubprocessError, AttributeError):
        return None
    return None

def detect_profile():
    ram = memory_gib()
    cores = os.cpu_count() or 1
    system = platform.system() or "Unknown"
    arch = platform.machine() or "Unknown"
    if ram is None:
        tier, mode = "unknown", "deterministic"
    elif ram < 4:
        tier, mode = "minimal", "deterministic"
    elif ram < 8:
        tier, mode = "light", "local-small-optional"
    elif ram < 16:
        tier, mode = "balanced", "local-small"
    elif ram < 32:
        tier, mode = "performance", "local-medium"
    else:
        tier, mode = "high-performance", "local-large"
    if cores < 4 and mode.startswith("local-"):
        mode = "deterministic" if ram is None or ram < 8 else "local-small-optional"
    return {
        "os": system, "architecture": arch, "ram_gib": ram,
        "cpu_cores": cores, "tier": tier, "recommended_mode": mode,
    }

def recommend_models(profile):
    tier = profile["tier"]
    if tier == "minimal":
        return []
    if tier == "light":
        return ["qwen2.5-coder:0.5b"]
    if tier == "balanced":
        return ["qwen2.5-coder:1.5b", "qwen2.5-coder:0.5b"]
    if tier == "performance":
        return ["qwen2.5-coder:3b", "qwen2.5-coder:1.5b"]
    if tier == "high-performance":
        return ["qwen2.5-coder:7b", "qwen2.5-coder:3b", "qwen2.5-coder:1.5b"]
    return ["qwen2.5-coder:0.5b"] if profile.get("ram_gib") and profile["ram_gib"] >= 4 else []

def resolve_model(requested, installed_models, profile):
    if requested != "auto":
        return requested
    installed = set(installed_models)
    for candidate in recommend_models(profile):
        if candidate in installed or any(x.startswith(candidate + "-") for x in installed):
            return candidate
    return None

def main():
    profile = detect_profile()
    profile["recommended_models"] = recommend_models(profile)
    print(json.dumps(profile, indent=2))
    if not profile["recommended_models"]:
        print("Local LLM not recommended on this hardware; deterministic mode remains available.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
