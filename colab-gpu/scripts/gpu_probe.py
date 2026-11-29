"""Probe a Colab VM: GPU name/memory/driver, CPUs, RAM, matmul TFLOPS.

Run: colab run --gpu L4 --timeout 300 gpu_probe.py
"""
import os
import subprocess
import sys
import time

try:
    smi = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
        capture_output=True, text=True, timeout=60)
    print("nvidia-smi:", smi.stdout.strip() if smi.returncode == 0 else f"error {smi.returncode}: {smi.stderr.strip()}")
except (FileNotFoundError, subprocess.TimeoutExpired) as e:
    print("nvidia-smi:", type(e).__name__)
print("system_cpus:", os.cpu_count())
print("system_ram_gib:", round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30, 1))

import torch  # preinstalled on Colab images

if torch.cuda.is_available():
    # bf16 is native from compute capability 8 (A100, L4); T4 (7.5) gets fp16 instead.
    dtype = torch.bfloat16 if torch.cuda.get_device_capability()[0] >= 8 else torch.float16
    n, iters = 8192, 20
    a = torch.randn(n, n, device="cuda", dtype=dtype)
    b = torch.randn(n, n, device="cuda", dtype=dtype)
    a @ b  # warm-up
    torch.cuda.synchronize()
    t = time.perf_counter()
    for _ in range(iters):
        a @ b
    torch.cuda.synchronize()
    print(f"{str(dtype).split('.')[-1]}_tflops:", round(2 * n**3 * iters / (time.perf_counter() - t) / 1e12, 1))
else:
    print("cuda: not available", file=sys.stderr)
    sys.exit(1)
