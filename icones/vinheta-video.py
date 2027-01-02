"""Exporta a vinheta (icones/vinheta-quadro.js) em MP4, com som. Precisa de playwright e ffmpeg.

Uso: python3 icones/vinheta-video.py SAIDA.mp4 [LARGURA ALTURA]
"""
import base64, os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
js = pathlib.Path(__file__).resolve().parent.parent / "icones/vinheta-quadro.js"
sai, W, H = sys.argv[1], *(map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (1920, 1080))
FPS, SEG = 30, 6.3
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    b = p.chromium.launch(); g = b.new_page(); g.set_content("<canvas></canvas>"); g.add_script_tag(path=str(js))
    som = g.evaluate("""async s=>{const a=new OfflineAudioContext(1,48000*s,48000);PTNVinheta.agenda(a,0);
      const d=(await a.startRendering()).getChannelData(0),u=new Uint8Array(d.buffer);let t='';for(let i=0;i<u.length;i+=32768)t+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(t)}""", SEG)
    raw = pathlib.Path(tmp, "som.f32"); raw.write_bytes(base64.b64decode(som))
    g.evaluate("([w,h])=>{window.c=document.querySelector('canvas');c.width=w;c.height=h;window.x=c.getContext('2d')}", [W, H])
    parcial = sai + ".parcial.mp4"
    f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", str(raw),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", parcial], stdin=subprocess.PIPE)
    for i in range(round(FPS * SEG)):
        u = g.evaluate("t=>{PTNVinheta.quadro(x,c.width,c.height,t);return c.toDataURL('image/jpeg',.95)}", i / FPS)
        f.stdin.write(base64.b64decode(u.split(",")[1]))
    f.stdin.close(); assert f.wait() == 0; os.replace(parcial, sai)
