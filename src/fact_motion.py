"""Original explanatory motion graphics for source-backed trivia stories."""
import math
import subprocess
import tempfile
from PIL import Image, ImageDraw


def render_orbital_visibility(duration, output, font, ffmpeg="ffmpeg", moon=None):
    """An explicitly schematic view; no invented orbit heights or image data."""
    width, height, fps = 1080, 1920, 24
    base = Image.new("RGB", (width, height), (5, 16, 31))
    gradient = ImageDraw.Draw(base)
    for y in range(height):
        ratio = y / height
        gradient.line((0, y, width, y), fill=(5 + int(8*ratio), 16 + int(12*ratio), 31 + int(15*ratio)))
    with tempfile.TemporaryFile() as errors:
        process = subprocess.Popen([
            ffmpeg, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{width}x{height}", "-r", str(fps), "-i", "-",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
            "-pix_fmt", "yuv420p", "-an", "-t", str(duration), str(output),
        ], stdin=subprocess.PIPE, stderr=errors)
        try:
            for index in range(math.ceil(duration * fps)):
                t = index / fps
                image = base.copy()
                d = ImageDraw.Draw(image)
                if moon:
                    _moon_frame(image, d, font, moon, t, duration)
                    process.stdin.write(image.tobytes())
                    continue
                # Large diagram between the headline and caption safe areas.
                d.rounded_rectangle((70, 555, 950, 830), radius=30, fill=(14, 38, 48))
                # The lens samples the very same terrain that appears below it.
                phase=0.5-0.5*math.cos(t*0.88)
                scan=208+round(595*phase)
                def terrain(x):
                    return 695+24*math.sin(x*.014)+9*math.sin(x*.036)
                for ridge in range(-4,5):
                    pts=[(x,terrain(x+ridge*17)+ridge*17) for x in range(90,934,4)]
                    d.line(pts,fill=(32,78+ridge*3,80+ridge*3),width=2)
                wall=[(x,terrain(x)) for x in range(90,934,3)]
                d.line(wall,fill=(122,155,136),width=5)
                for x in range(116,930,81):
                    y=terrain(x)
                    d.rectangle((x-4,y-4,x+4,y+4),fill=(151,173,145))
                cy=round(terrain(scan))
                radius=65
                detail=image.crop((scan-23,cy-23,scan+23,cy+23)).resize((130,130),Image.Resampling.BICUBIC)
                mask=Image.new("L",detail.size)
                ImageDraw.Draw(mask).ellipse((0,0,129,129),fill=255)
                image.paste(detail,(scan-radius,cy-radius),mask)
                d.ellipse((scan-radius,cy-radius,scan+radius,cy+radius),outline=(125,211,252),width=4)
                for k in (-1,1):
                    d.line((scan+42*k,cy,scan+63*k,cy),fill="white",width=3)
                d.rectangle((90,773,932,827),fill=(14,38,48))
                d.text((102, 579), "SCHEMATISCHE DARSTELLUNG", font=font(24), fill=(155, 182, 194))
                message = ("Länge allein reicht nicht" if t < duration*.40 else
                           "Breite und Kontrast entscheiden" if t < duration*.75 else
                           "Kameraaufnahme ≠ bloßes Auge")
                d.text((102, 777), message, font=font(34), fill=(225, 241, 248))
                process.stdin.write(image.tobytes())
            process.stdin.close()
        except BaseException:
            process.kill()
            process.wait()
            raise
        if process.wait() != 0:
            errors.seek(0)
            raise RuntimeError(errors.read().decode(errors="replace")[-2500:])
    return str(output)


def _moon_frame(image, draw, font, moon, t, duration):
    """Schematic motion, independent of external stock footage."""
    import random
    rng = random.Random(72)
    for i in range(165):
        x, y = (rng.randrange(1080) + t * (i % 4 + 1)) % 1080, rng.randrange(1920)
        draw.ellipse((x,y,x+2,y+2), fill="#8396ab")
    x, y = 520, 693
    gold = "#ffd79c"
    label = {"Phobos":"MARS  /  PHOBOS", "Triton":"NEPTUN  /  TRITON",
             "Hyperion":"SATURN  /  HYPERION"}[moon]
    draw.text((80,1290), label, font=font(32), fill="#c6ecff")
    draw.text((80,1340), "Schematische Darstellung", font=font(26), fill="#abcdde")
    if moon == "Hyperion":
        # A rotating irregular body with impact craters in body coordinates.
        angle = .62*t + .82*math.sin(1.6*t)
        def project(u,v):
            u *= 1 + .21*math.cos(1.3*t)
            return x+u*math.cos(angle)-v*math.sin(angle), y+u*math.sin(angle)+v*math.cos(angle)
        outline = []
        for i in range(36):
            a = i * math.tau / 36
            k = 1+.08*math.sin(a*5)+.045*math.cos(a*7)
            outline.append(project(146*k*math.cos(a),116*k*math.sin(a)))
        draw.polygon(outline,fill="#d8b69b")
        for _ in range(46):
            a, r = rng.random()*math.tau, math.sqrt(rng.random())*.81
            u,v = project(146*r*math.cos(a),116*r*math.sin(a))
            z = rng.randint(6,19)
            draw.ellipse((u-z,v-z,u+z,v+z),fill="#795c4c",outline="#f7dec4",width=3)
        return
    mars = moon == "Phobos"
    phase = max(0,min(1,(t/duration-.29)*2))
    phase = phase*phase*(3-2*phase)
    radius = 372 - (174*phase if mars else 0)
    draw.ellipse((x-radius,y-radius*.41,x+radius,y+radius*.41),outline="#61809a",width=3)
    base = (254,124,70) if mars else (76,157,251)
    for r in range(120,0,-2):
        u,v = x-(120-r)*.42,y-(120-r)*.44
        draw.ellipse((u-r,v-r,u+r,v+r),fill=tuple(int(c*(1-.65*(r/120)**2)) for c in base))
    if not mars:
        # Clockwise planet rotation and opposite orbital motion.
        draw.arc((x-83,y-83,x+83,y+83),-85,120,fill="white",width=6)
        draw.polygon([(464,737),(491,738),(484,761)],fill="white")
    a = (1 if mars else -1)*t*1.41
    split = max(0,min(1,(t/duration-.73)*7)) if mars else 0
    for i in range(62 if split else 1):
        angle = a + i*math.tau*split/62
        u,v = x+radius*math.cos(angle), y+.41*radius*math.sin(angle)
        if v < y and (u-x)**2+(v-y)**2 < 120**2:
            continue
        r = 30-26*split
        draw.ellipse((u-r,v-r*.79,u+r,v+r*.79),fill=gold if mars else "#d2f5ff")
    if split:
        draw.text((535,1340), "Möglicher Ring", font=font(30), fill=gold)
