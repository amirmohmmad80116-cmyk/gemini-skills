import os
import math
import struct
import wave
import subprocess

from PIL import Image, ImageDraw, ImageFont
import arabic_reshaper
from bidi.algorithm import get_display


OUT = "/mnt/session/outputs"
W, H = 1280, 720
FPS = 24
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

COLORS = {
    "bg": "#071426",
    "panel": "#10233D",
    "white": "#F7FAFC",
    "cyan": "#50C8FF",
    "yellow": "#FFD166",
    "green": "#5EE6A8",
    "red": "#FF6B6B",
    "muted": "#A9BED1",
}


def fa(text):
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT, size)


def text(draw, xy, text_value, size, fill, bold=False, anchor="mm"):
    draw.text(xy, fa(text_value), font=font(size, bold), fill=fill, anchor=anchor)


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def arrow(draw, start, end, color, width=5):
    draw.line([start, end], fill=color, width=width)
    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    size = 12
    p1 = (end[0] - size * math.cos(angle - math.pi / 6),
          end[1] - size * math.sin(angle - math.pi / 6))
    p2 = (end[0] - size * math.cos(angle + math.pi / 6),
          end[1] - size * math.sin(angle + math.pi / 6))
    draw.polygon([end, p1, p2], fill=color)


def base_frame(frame, title, subtitle=None):
    im = Image.new("RGB", (W, H), COLORS["bg"])
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 10), fill=COLORS["cyan"])
    text(d, (640, 62), title, 50, COLORS["white"], True)
    if subtitle:
        text(d, (640, 112), subtitle, 26, COLORS["muted"])
    return im, d


def draw_scene1(i, n):
    im, d = base_frame(i, "حرکت پرتابی چیست؟", "جسمی با شتاب گرانشی و حرکت افقی آغاز می‌کند")
    ground_y = 610
    d.rectangle((0, ground_y, W, H), fill="#0E2A22")
    d.line((70, ground_y, 1210, ground_y), fill=COLORS["green"], width=4)

    t = (i / FPS) / 9.0
    x0, y0 = 130, 540
    for k in range(1, 95):
        u = k / 94
        x = x0 + u * 900
        y = y0 - 300 * u * (1 - u)
        if k == 1:
            prev = (x, y)
        d.line((prev[0], prev[1], x, y), fill=COLORS["cyan"], width=3)
        prev = (x, y)

    u = min(t * 1.08, 1)
    px = x0 + u * 900
    py = y0 - 300 * u * (1 - u)
    d.ellipse((px - 18, py - 18, px + 18, py + 18), fill=COLORS["yellow"])
    d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=COLORS["white"])
    arrow(d, (x0 - 20, y0), (x0 + 170, y0 - 115), COLORS["red"], 6)
    text(d, (px, py - 45), "جسم پرتاب‌شده", 22, COLORS["white"], True)

    rounded(d, (820, 145, 1190, 310), 24, COLORS["panel"], COLORS["cyan"], 2)
    text(d, (1005, 182), "دو مؤلفه", 27, COLORS["cyan"], True)
    text(d, (1005, 235), "سرعت افقی ثابت", 25, COLORS["white"])
    text(d, (1005, 280), "سرعت عمودی متغیر", 25, COLORS["white"])
    return im


def draw_scene2(i, n):
    im, d = base_frame(i, "پرتاب افقی", "ارتفاع ثابت با سرعت افقی اولیه")
    ground_y = 610
    d.rectangle((0, ground_y, W, H), fill="#0E2A22")
    d.line((100, ground_y, 1180, ground_y), fill=COLORS["green"], width=4)

    start_x, start_y = 210, 250
    d.line((start_x, start_y, start_x, ground_y), fill=COLORS["muted"], width=2)
    d.ellipse((start_x - 8, ground_y - 8, start_x + 8, ground_y + 8),
              outline=COLORS["muted"], width=3)

    u = min((i / FPS) / 9.0 * 1.1, 1)
    px = 210 + u * 760
    py = 250 + 360 * u * u
    d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=COLORS["yellow"])

    arrow(d, (px - 5, py), (px + 90, py), COLORS["cyan"], 5)
    arrow(d, (px, py - 5), (px, py + 90), COLORS["red"], 5)
    text(d, (px + 55, py - 25), "vx", 24, COLORS["cyan"], True)
    text(d, (px - 25, py + 60), "vy", 24, COLORS["red"], True)

    rounded(d, (760, 145, 1190, 330), 24, COLORS["panel"], COLORS["cyan"], 2)
    text(d, (975, 185), "معادلات", 28, COLORS["cyan"], True)
    text(d, (975, 238), "vx = v0", 28, COLORS["white"], True)
    text(d, (975, 286), "vy = gt", 28, COLORS["white"], True)
    text(d, (975, 334), "y = h - ½gt²", 26, COLORS["white"], True)
    return im


def draw_scene3(i, n):
    im, d = base_frame(i, "پرتاب با زاویه", "بردار سرعت به مؤلفه‌های افقی و عمودی تجزیه می‌شود")
    ground_y = 610
    d.rectangle((0, ground_y, W, H), fill="#0E2A22")
    d.line((100, ground_y, 1180, ground_y), fill=COLORS["green"], width=4)

    u = min((i / FPS) / 9.0 * 1.15, 1)
    px = 150 + 840 * u
    py = 540 - 330 * 4 * u * (1 - u)
    d.ellipse((px - 18, py - 18, px + 18, py + 18), fill=COLORS["yellow"])

    angle = math.radians(48)
    sx, sy = 150, 540
    arrow(d, (sx, sy), (sx + 180 * math.cos(angle),
                         sy - 180 * math.sin(angle)), COLORS["cyan"], 6)
    arrow(d, (sx + 180 * math.cos(angle), sy),
             (sx + 180 * math.cos(angle), sy - 180 * math.sin(angle)),
          COLORS["red"], 5)
    arrow(d, (sx, sy), (sx + 180 * math.cos(angle), sy),
          COLORS["cyan"], 5)
    text(d, (270, 475), "v0x", 24, COLORS["cyan"], True)
    text(d, (365, 420), "v0y", 24, COLORS["red"], True)

    rounded(d, (760, 145, 1190, 330), 24, COLORS["panel"], COLORS["cyan"], 2)
    text(d, (975, 185), "تجزیه", 28, COLORS["cyan"], True)
    text(d, (975, 238), "vx = v0 cos θ", 27, COLORS["white"], True)
    text(d, (975, 286), "vy = v0 sin θ − gt", 27, COLORS["white"], True)
    text(d, (975, 334), "θ زاویه پرتاب است", 24, COLORS["muted"])
    return im


def draw_scene4(i, n):
    im, d = base_frame(i, "برد، ارتفاع، بیشینه؟", "زاویه و سرعت اولیه مسیر را تغییر می‌دهند")
    ground_y = 610
    d.rectangle((0, ground_y, W, H), fill="#0E2A22")
    d.line((100, ground_y, 1180, ground_y), fill=COLORS["green"], width=4)

    curves = [
        (COLORS["muted"], 0.42),
        (COLORS["cyan"], 0.62),
        (COLORS["yellow"], 0.82),
    ]
    for color, amp in curves:
        pts = []
        for k in range(101):
            u = k / 100
            x = 150 + u * 980
            y = 540 - amp * 520 * u * (1 - u)
            pts.append((x, y))
        d.line(pts, fill=color, width=4)

    u = min((i / FPS) / 9.0, 1)
    px = 150 + 980 * u
    py = 540 - 0.82 * 520 * u * (1 - u)
    d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=COLORS["yellow"])

    rounded(d, (120, 145, 700, 330), 24, COLORS["panel"], COLORS["cyan"], 2)
    text(d, (410, 185), "فرمول‌ها", 29, COLORS["cyan"], True)
    text(d, (410, 238), "R = v0² sin(2θ) / g", 30, COLORS["white"], True)
    text(d, (410, 286), "H = v0² sin²θ / 2g", 30, COLORS["white"], True)
    text(d, (410, 334), "برای h = 0 در یک سطح افقی", 23, COLORS["muted"])
    return im


SCENES = [
    ("scene1.mp4", 9, draw_scene1),
    ("scene2.mp4", 9, draw_scene2),
    ("scene3.mp4", 9, draw_scene3),
    ("scene4.mp4", 9, draw_scene4),
]


def render_scene(filename, seconds, draw_func):
    path = os.path.join(OUT, filename)
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
        f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-preset", "fast",
        "-crf", "18", "-pix_fmt", "yuv420p", path,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(seconds * FPS):
        im = draw_func(i, seconds * FPS)
        proc.stdin.write(im.tobytes())
        if i in (0, seconds * FPS - 1):
            im.save(os.path.join(OUT, f"{filename[:-4]}-still.png"))
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed for {filename}")
    return path


def make_music(seconds):
    path = os.path.join(OUT, "music.wav")
    rate = 44100
    bpm = 80
    beat = 60 / bpm
    chords = [
        (261.63, 329.63, 392.00),
        (220.00, 261.63, 329.63),
        (174.61, 220.00, 261.63),
        (196.00, 246.94, 293.66),
    ]
    total = int(rate * seconds)
    fade_out_start = max(0, seconds - 2)
    with wave.open(path, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        data = bytearray()
        for i in range(total):
            t = i / rate
            chord_idx = int(t / (beat * 4)) % len(chords)
            beat_phase = (t % beat) / beat
            chord = chords[chord_idx]
            tone = 0.0
            for freq in chord:
                tone += math.sin(2 * math.pi * freq * t) * 0.028
                tone += math.sin(2 * math.pi * freq * 0.5 * t) * 0.012
            pulse = max(0.0, 1.0 - beat_phase) * 0.08
            sample = tone + pulse * math.sin(2 * math.pi * 130.81 * t)
            if t < 1:
                sample *= t
            if t >= fade_out_start:
                sample *= max(0.0, (seconds - t) / 2.0)
            sample = max(-0.25, min(0.25, sample))
            data += struct.pack("<h", int(sample * 32767))
        wav.writeframes(data)
    return path


def run(cmd):
    subprocess.run(cmd, check=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        path = os.path.join(OUT, old)
        if os.path.isfile(path):
            os.remove(path)

    paths = [render_scene(filename, seconds, draw_func)
             for filename, seconds, draw_func in SCENES]

    concat = os.path.join(OUT, "concat.txt")
    with open(concat, "w", encoding="utf-8") as f:
        for path in paths:
            f.write(f"file '{path}'\n")

    joined = os.path.join(OUT, "joined.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
         "-i", concat, "-c", "copy", joined])

    music = make_music(36)
    final = os.path.join(OUT, "explainer.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", joined, "-i", music,
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "128k", "-t", "36", "-shortest", final])

    preview = os.path.join(OUT, "explainer-preview.gif")
    palette = os.path.join(OUT, "palette.png")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", final,
         "-vf", "fps=10,scale=640:-1:flags=lanczos,palettegen=reserve_transparent=0",
         palette])
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-i", palette,
         "-lavfi", "fps=10,scale=640:-1:flags=lanczos[x];[x][1:v]paletteuse",
         "-loop", "0", preview])

    stills = [
        os.path.join(OUT, "scene1-still.png"),
        os.path.join(OUT, "scene2-still.png"),
        os.path.join(OUT, "scene3-still.png"),
        os.path.join(OUT, "scene4-still.png"),
    ]
    sheet = os.path.join(OUT, "explainer-stills.png")
    run(["ffmpeg", "-y", "-loglevel", "error",
         "-i", stills[0], "-i", stills[1], "-i", stills[2], "-i", stills[3],
         "-filter_complex",
         "[0:v][1:v]hstack=inputs=2[top];[2:v][3:v]hstack=inputs=2[bottom];"
         "[top][bottom]vstack=inputs=2,scale=1280:-1",
         "-frames:v", "1", sheet])


if __name__ == "__main__":
    main()
