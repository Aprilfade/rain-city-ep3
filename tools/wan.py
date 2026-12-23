#!/usr/bin/env python3
"""Small, dependency-free client for the local Wan2.2 TI2V ComfyUI setup.

Examples:
  python wan.py run --image still.png --prompt-file prompt.txt --out out.mp4
  python wan.py batch --jobs jobs.json --outdir clips --manifest manifest.json
  python wan.py status
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(r"D:\ComfyUI-Wan")
COMFY = ROOT / "ComfyUI"
INPUT = COMFY / "input"
OUTPUT = COMFY / "output"
BASE = "http://127.0.0.1:8188"
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent

DEFAULT_NEGATIVE = (
    "overexposed, oversaturated, captions, subtitles, watermark, artifacts, "
    "poor details, low quality, still frame, blur, distortion, deformed eyes, "
    "horror, glitch, static, bad anatomy, changing camera angle, rapid movement, "
    "talking, open mouth, lip sync, extra people"
)


def node(kind: str, **inputs):
    return {"class_type": kind, "inputs": inputs}


def graph(
    image: str,
    prompt: str,
    negative: str,
    width: int,
    height: int,
    frames: int,
    fps: int,
    steps: int,
    cfg: float,
    seed: int,
    shift: float,
    prefix: str,
    *,
    sampler: str = "uni_pc",
    scheduler: str = "simple",
    weight_dtype: str = "default",
    filename: str | None = None,
):
    if (frames - 1) % 4 != 0:
        raise ValueError("frames must be 4n+1 for Wan2.2 (e.g. 33, 49, 65, 81)")
    return {
        "1": node(
            "UNETLoader",
            unet_name="wan2.2_ti2v_5B_fp16.safetensors",
            weight_dtype=weight_dtype,
        ),
        "2": node(
            "CLIPLoader",
            clip_name="umt5_xxl_fp8_e4m3fn_scaled.safetensors",
            type="wan",
            device="default",
        ),
        "3": node("VAELoader", vae_name="wan2.2_vae.safetensors"),
        "4": node("LoadImage", image=filename or image),
        "5": node("CLIPTextEncode", clip=["2", 0], text=prompt),
        "6": node("CLIPTextEncode", clip=["2", 0], text=negative),
        "7": node(
            "Wan22ImageToVideoLatent",
            vae=["3", 0],
            start_image=["4", 0],
            width=width,
            height=height,
            length=frames,
            batch_size=1,
        ),
        "8": node("ModelSamplingSD3", model=["1", 0], shift=shift),
        "9": node(
            "KSampler",
            seed=seed,
            steps=steps,
            cfg=cfg,
            sampler_name=sampler,
            scheduler=scheduler,
            denoise=1.0,
            model=["8", 0],
            positive=["5", 0],
            negative=["6", 0],
            latent_image=["7", 0],
        ),
        "10": node("VAEDecode", samples=["9", 0], vae=["3", 0]),
        "11": node("CreateVideo", images=["10", 0], fps=float(fps)),
        "12": node(
            "SaveVideo",
            video=["11", 0],
            filename_prefix=prefix,
            format="mp4",
            **{
                "format.codec": "h264",
                "format.codec.encoding": "auto",
            },
        ),
    }


def http_json(path: str, body=None, timeout: float = 30.0):
    data = None
    headers = {}
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE + path, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def server_ready() -> bool:
    try:
        http_json("/system_stats", timeout=3)
        return True
    except Exception:
        return False


def ensure_server(timeout: float = 120.0) -> None:
    if server_ready():
        return
    cmd = PROJECT.parent / "does-not-exist"
    # Prefer the launcher left with the project, falling back to the installed copy.
    launcher = PROJECT / "outputs" / "启动本地视频.cmd"
    if not launcher.exists():
        launcher = HERE / "start_comfyui.cmd"
    if launcher.exists():
        # The launcher opens a browser by design when starting through --auto-launch;
        # for background jobs start ComfyUI directly without opening a window.
        python = ROOT / "venv" / "Scripts" / "python.exe"
        env = os.environ.copy()
        env.update(
            {
                "PYTHONNOUSERSITE": "1",
                "HF_HUB_OFFLINE": "1",
                "HF_HOME": str(ROOT / "setup" / "hf"),
                "PATH": r"D:\ffmpeg;" + env.get("PATH", ""),
            }
        )
        args = [
            str(python),
            "-X",
            "utf8",
            "-s",
            "main.py",
            "--listen",
            "127.0.0.1",
            "--port",
            "8188",
            "--offline",
            "--disable-auto-launch",
            "--disable-all-custom-nodes",
            "--reserve-vram",
            "1.1",
            "--disable-dynamic-vram",
            "--disable-pinned-memory",
            "--preview-method",
            "none",
        ]
        log_dir = ROOT / "logs"
        log_dir.mkdir(exist_ok=True)
        with open(log_dir / "err.log", "ab") as err, open(
            log_dir / "out.log", "ab"
        ) as out:
            subprocess.Popen(
                args, cwd=str(COMFY), env=env, stdout=out, stderr=err
            )
    deadline = time.time() + timeout
    while time.time() < deadline:
        if server_ready():
            return
        time.sleep(2)
    raise RuntimeError("ComfyUI did not become ready in time")


def safe_copy_to_input(image: Path, target_name: str) -> None:
    INPUT.mkdir(parents=True, exist_ok=True)
    dst = INPUT / target_name
    if image.resolve() != dst.resolve():
        shutil.copy2(image, dst)


def submit(g) -> str:
    try:
        res = http_json("/prompt", {"prompt": g})
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:2500]
        raise RuntimeError(f"ComfyUI rejected the workflow: {detail}") from e
    if res.get("node_errors"):
        raise RuntimeError(f"Workflow node errors: {res['node_errors']}")
    return res["prompt_id"]


def wait(prompt_id: str, timeout: float = 1800.0, verbose: bool = True):
    start = time.time()
    last_file = None
    while time.time() - start < timeout:
        hist = http_json(f"/history/{prompt_id}")
        if prompt_id in hist:
            entry = hist[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(
                    "ComfyUI execution failed: "
                    + json.dumps(status, ensure_ascii=False)[:2500]
                )
            outputs = entry.get("outputs", {})
            files = []
            for out in outputs.values():
                for key in ("images", "videos", "gifs"):
                    for item in out.get(key, []) or []:
                        if item.get("type") == "output":
                            files.append(item)
            if files:
                return files, time.time() - start, entry
        # Show progress from the log tails at most once every 10 seconds.
        if verbose:
            try:
                tail = (ROOT / "logs" / "err.log").read_text(
                    encoding="utf-8", errors="replace"
                )[-1800:]
                lines = [x.strip() for x in tail.splitlines() if "it/s" in x or "s/it" in x]
                if lines and lines[-1] != last_file:
                    last_file = lines[-1]
                    print("  " + last_file[-90:], flush=True)
            except OSError:
                pass
        time.sleep(3)
    raise TimeoutError(f"Timed out waiting for prompt {prompt_id}")


def run_one(spec: dict, outdir: Path, index: int) -> dict:
    ensure_server()
    image = Path(spec["image"]).expanduser()
    if not image.is_absolute():
        image = PROJECT / image
    image = image.resolve()
    if not image.is_file():
        raise FileNotFoundError(f"missing start image: {image}")
    # Keep the image name readable and unique so a changed image never gets
    # confused with a cached ComfyUI input.
    stem = "".join(c if c.isalnum() or c in "-_" else "_" for c in image.stem)[:40]
    target_name = spec.get("input_name") or f"wan_{index:02d}_{stem}{image.suffix.lower()}"
    safe_copy_to_input(image, target_name)
    prompt = spec.get("prompt", "")
    if not prompt and spec.get("prompt_file"):
        prompt = Path(spec["prompt_file"]).read_text(encoding="utf-8").strip()
    if not prompt:
        raise ValueError("each job needs prompt or prompt_file")
    negative = spec.get("negative", DEFAULT_NEGATIVE)
    if negative == "<default>":
        negative = DEFAULT_NEGATIVE
    prefix = spec.get("prefix") or f"WanLocal/ep3/{index:02d}_{stem}"
    g = graph(
        image=str(image),
        prompt=prompt,
        negative=negative,
        width=int(spec.get("width", 832)),
        height=int(spec.get("height", 480)),
        frames=int(spec.get("frames", 49)),
        fps=int(spec.get("fps", 24)),
        steps=int(spec.get("steps", 24)),
        cfg=float(spec.get("cfg", 4.5)),
        seed=int(spec.get("seed", 5600871)),
        shift=float(spec.get("shift", 5.0)),
        prefix=prefix,
        sampler=spec.get("sampler", "uni_pc"),
        scheduler=spec.get("scheduler", "simple"),
        weight_dtype=spec.get("weight_dtype", "default"),
        filename=target_name,
    )
    (outdir / f"{index:02d}_request.json").write_text(
        json.dumps(g, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    prompt_id = submit(g)
    print(f"[{index:02d}] queued {prompt_id}: {spec.get('name', image.stem)}", flush=True)
    files, elapsed, entry = wait(prompt_id)
    item = files[0]
    src = OUTPUT / item.get("subfolder", "") / item["filename"]
    out = Path(spec.get("out") or (outdir / f"{index:02d}_{spec.get('name', image.stem)}.mp4"))
    if not out.is_absolute():
        out = PROJECT / out
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, out)
    rec = {
        "index": index,
        "name": spec.get("name", image.stem),
        "prompt_id": prompt_id,
        "out": str(out),
        "source": str(src),
        "elapsed_s": round(elapsed, 1),
        "seed": int(spec.get("seed", 5600871)),
        "width": int(spec.get("width", 832)),
        "height": int(spec.get("height", 480)),
        "frames": int(spec.get("frames", 49)),
        "fps": int(spec.get("fps", 24)),
        "steps": int(spec.get("steps", 24)),
        "cfg": float(spec.get("cfg", 4.5)),
        "prompt": prompt,
        "negative": negative,
    }
    print(f"[{index:02d}] done in {elapsed:.1f}s -> {out}", flush=True)
    return rec


def cmd_run(a):
    spec = {
        "name": a.name,
        "image": a.image,
        "prompt": a.prompt,
        "prompt_file": a.prompt_file,
        "negative": a.negative,
        "width": a.width,
        "height": a.height,
        "frames": a.frames,
        "fps": a.fps,
        "steps": a.steps,
        "cfg": a.cfg,
        "seed": a.seed,
        "shift": a.shift,
        "prefix": a.prefix,
        "out": a.out,
    }
    rec = run_one(spec, HERE, 0)
    print(json.dumps(rec, ensure_ascii=False, indent=2))


def cmd_batch(a):
    jobs = json.loads(Path(a.jobs).read_text(encoding="utf-8-sig"))
    if isinstance(jobs, dict):
        jobs = [jobs]
    outdir = Path(a.outdir)
    if not outdir.is_absolute():
        outdir = PROJECT / outdir
    outdir.mkdir(parents=True, exist_ok=True)
    manifest_path = outdir / "manifest.json"
    manifest = []
    if manifest_path.exists() and not a.overwrite:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    done = {x["name"] for x in manifest} if a.resume else set()
    for i, spec in enumerate(jobs):
        if spec["name"] in done:
            print(f"[{i:02d}] skip existing {spec['name']}", flush=True)
            continue
        rec = run_one(spec, outdir, i)
        manifest.append(rec)
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    print(f"All done: {len(manifest)} clip(s) in {outdir}", flush=True)


def cmd_status(a):
    try:
        q = http_json("/queue")
        s = http_json("/system_stats")
        dev = (s.get("devices") or [{}])[0]
        print(
            json.dumps(
                {
                    "running": len(q.get("queue_running", [])),
                    "pending": len(q.get("queue_pending", [])),
                    "pytorch": s.get("system", {}).get("pytorch_version"),
                    "vram_total": dev.get("vram_total"),
                    "vram_free": dev.get("vram_free"),
                },
                ensure_ascii=False,
            )
        )
        for run in q.get("queue_running", []):
            print("running:", run[-1] if isinstance(run, list) else run)
    except Exception as e:
        print("offline:", e)
        sys.exit(1)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run")
    r.add_argument("--image", required=True)
    r.add_argument("--prompt")
    r.add_argument("--prompt-file")
    r.add_argument("--negative", default=DEFAULT_NEGATIVE)
    r.add_argument("--out", required=True)
    r.add_argument("--name", default="clip")
    r.add_argument("--width", type=int, default=832)
    r.add_argument("--height", type=int, default=480)
    r.add_argument("--frames", type=int, default=49)
    r.add_argument("--fps", type=int, default=24)
    r.add_argument("--steps", type=int, default=24)
    r.add_argument("--cfg", type=float, default=4.5)
    r.add_argument("--seed", type=int, default=5600871)
    r.add_argument("--shift", type=float, default=5.0)
    r.add_argument("--prefix", default=None)
    r.set_defaults(fn=cmd_run)

    b = sub.add_parser("batch")
    b.add_argument("--jobs", required=True)
    b.add_argument("--outdir", default="work/local/out")
    b.add_argument("--overwrite", action="store_true")
    b.add_argument("--resume", action="store_true")
    b.set_defaults(fn=cmd_batch)

    s = sub.add_parser("status")
    s.set_defaults(fn=cmd_status)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
