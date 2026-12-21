"""Original explanatory motion graphics for source-backed trivia stories."""
import math
import subprocess
import tempfile
from PIL import Image, ImageDraw


def render_orbital_visibility(duration, output, font, ffmpeg="ffmpeg"):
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
