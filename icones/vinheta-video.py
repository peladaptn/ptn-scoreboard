"""Exporta a vinheta (telao/vinheta.js) em MP4, com som. Precisa de playwright e ffmpeg.

Uso: python3 icones/vinheta-video.py SAIDA.mp4 [LARGURA ALTURA]
"""
import base64, os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
js = pathlib.Path(__file__).resolve().parent.parent / "telao/vinheta.js"
sai, W, H = sys.argv[1], *(map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (1920, 1080))
FPS, SEG = 30, 6.3
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    b = p.chromium.launch(args=["--enable-unsafe-swiftshader"]); g = b.new_page(viewport={"width": W, "height": H})
    g.set_content('<body style="margin:0"><div id="c" style="position:fixed;inset:0"></div>')
    g.evaluate("Object.defineProperty(navigator,'hardwareConcurrency',{value:16})"); g.add_script_tag(path=str(js))
    som = g.evaluate("""async s=>{const a=new OfflineAudioContext(1,48000*s,48000);PTNVinheta.agenda(a,0);
      const d=(await a.startRendering()).getChannelData(0),u=new Uint8Array(d.buffer);let t='';for(let i=0;i<u.length;i+=32768)t+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(t)}""", SEG)
    raw = pathlib.Path(tmp, "som.f32"); raw.write_bytes(base64.b64decode(som)); parcial = sai + ".parcial.mp4"
    g.evaluate("([w,h])=>{window.k=document.createElement('canvas');k.width=w;k.height=h;window.x=k.getContext('2d');x.fillStyle='#0d0e11'}", [W, H])
    f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", str(raw),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", parcial], stdin=subprocess.PIPE)
    for i in range(round(FPS * SEG)):
        u = g.evaluate("t=>{PTNVinheta.quadro(c,t);x.fillRect(0,0,k.width,k.height);x.drawImage(PTNVinheta.tela,0,0,k.width,k.height);return k.toDataURL('image/jpeg',.95)}", i / FPS)
        f.stdin.write(base64.b64decode(u.split(",")[1]))
    f.stdin.close(); assert f.wait() == 0; os.replace(parcial, sai)
