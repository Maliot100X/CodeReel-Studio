import json, os, shlex, subprocess, time
from pathlib import Path


def log(msg):
    print(f"[codereel {time.strftime('%H:%M:%S')}] {msg}", flush=True)


def jload(p):
    return json.loads(Path(p).read_text())


def jsave(p, obj):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(obj, indent=1, ensure_ascii=False, default=str))
    return p


def run(cmd, cwd=None, env=None, log_file=None, check=True, capture=False):
    e = dict(os.environ)
    e.update(env or {})
    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        with open(log_file, "a") as lf:
            lf.write(f"$ {shlex.join(map(str, cmd))}\n")
            r = subprocess.run(list(map(str, cmd)), cwd=cwd, env=e, stdout=lf, stderr=subprocess.STDOUT, text=True)
    else:
        r = subprocess.run(list(map(str, cmd)), cwd=cwd, env=e, capture_output=capture, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"command failed ({r.returncode}): {shlex.join(map(str, cmd))}" + (f"\n{r.stderr[-2000:]}" if capture else f" (log {log_file})" if log_file else ""))
    return r


def ffprobe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def duration(path):
    return float(ffprobe(path)["format"]["duration"])


def stage_done(job, name, data=None):
    jsave(Path(job) / f"stage.{name}.done.json", {"stage": name, "at": time.strftime("%Y-%m-%d %H:%M:%S %Z"), **(data or {})})


def is_done(job, name):
    return (Path(job) / f"stage.{name}.done.json").exists()
