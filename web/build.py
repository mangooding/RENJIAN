"""Build the standalone GitHub Pages player from the film and the card collection."""
from pathlib import Path
from shutil import copyfile
from subprocess import check_output, run
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"
REPO = "https://github.com/mangooding/RENJIAN"
RELEASE = REPO + "/releases/download/v1.0.0"
MASTER = ROOT / "output/RENJIAN_4K.mp4"
DIGEST = "e7889ba325fd307c835d6add1b0139b5812375ab2bc5185887d815e484aafefe"


def copy(name):
    target = SITE / name
    target.parent.mkdir(exist_ok=True, parents=True)
    copyfile(ROOT / name, target)


def assets():
    SITE.mkdir(exist_ok=True)
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    for original, replacement in {
        '<html lang="zh-CN">': '<html lang="zh-CN" data-pages>',
        'poster="art/16.png"': 'poster="preview/16.webp"',
        'href="README.md"': f'href="{REPO}#readme"',
        'href="art/prompts.md"': f'href="{REPO}/blob/main/art/prompts.md"',
        'download href="output/': f'download href="{RELEASE}/',
        'href="UHD/01.png"': 'href="web/stills/01.webp"',
    }.items():
        if original not in page:
            raise ValueError("Missing player markup: " + original)
        page = page.replace(original, replacement)
    (SITE / "index.html").write_text(page, encoding="utf-8")
    copy("src/cut.js")
    copy("audio/score.wav")
    for name in ("index.html", "registry.css", "view.js", "roll.js", "marks.js", "registry.jpg"):
        copy("registry/" + name)
    for n in range(1, 25):
        for folder, ext in (("cards", "jpg"), ("thumbs", "jpg"), ("plates", "png")):
            copy(f"registry/{folder}/{n:02d}.{ext}")
    for n in range(1, 29):
        copy(f"art/{n:02d}.png")
        copy(f"web/stills/{n:02d}.webp")
    for folder, width in (("thumb", 208), ("preview", 1280)):
        (SITE / folder).mkdir(exist_ok=True)
        run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-start_number", "1",
             "-i", "art/%02d.png", "-vf", f"scale={width}:-2:flags=lanczos", "-frames:v", "28",
             "-c:v", "libwebp", "-quality", "84", "-compression_level", "3", "-f", "image2",
             folder + "/%02d.webp"], cwd=SITE, check=True)
        if len(list((SITE / folder).glob("*.webp"))) != 28:
            raise ValueError("Incomplete gallery")


def streams():
    if not MASTER.is_file():
        MASTER.parent.mkdir(exist_ok=True)
        run(["curl", "-fsSL", "--retry", "3", "-o", str(MASTER), RELEASE + "/" + MASTER.name], check=True)
    with MASTER.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != DIGEST:
            raise ValueError("Unexpected 4K release checksum")
    # Keep seeking within two seconds of a keyframe on both renditions.
    target = SITE / "output"
    target.mkdir(parents=True, exist_ok=True)
    args = ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(MASTER)]
    for mode, width, rate in (("HD", 1920, 5000), ("4K", 3840, 15000)):
        args += ["-map", "0:v:0", "-map", "0:a:0", "-c:a", "copy", "-c:v", "libx264",
                 "-vf", f"scale={width}:-2:flags=lanczos", "-pix_fmt", "yuv420p",
                 "-preset", "veryfast", "-crf", "21", "-maxrate", f"{rate}k",
                 "-bufsize", f"{2*rate}k", "-g", "48", "-movflags", "+faststart",
                 str(target / f"RENJIAN_{mode}.mp4")]
    run(args, check=True)


def validate():
    for mode, width in (("HD", 1920), ("4K", 3840)):
        path = SITE / f"output/RENJIAN_{mode}.mp4"
        video, audio = json.loads(check_output(["ffprobe", "-v", "error", "-show_streams",
                                                "-of", "json", str(path)]))["streams"]
        assert (video["width"], video["height"]) == (width, width * 9 // 16)
        assert video["codec_name"] == "h264" and int(video["nb_frames"]) == 2160
        assert audio["codec_name"] == "aac" and audio["channels"] == 2
        assert all(abs(float(t["duration"]) - 90) < .024 for t in (audio, video))
        print(path.name, path.stat().st_size)
    size = sum(p.stat().st_size for p in SITE.rglob("*") if p.is_file())
    print("Total bytes", size)
    assert size < 1_000_000_000


if __name__ == "__main__":
    assets()
    streams()
    validate()
