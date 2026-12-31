"""Draw the seamless textures in exkit/textures. Needs numpy and Pillow: python tools/textures.py"""
import numpy as np
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parent.parent/"exkit"/"textures"
def noise(w, h, fx, fy, seed, dx=0, dy=0):
    """Value noise that repeats: fx, fy whole cells across the tile."""
    T = np.random.default_rng(seed).random((fy, fx)); x = (np.arange(w)[None]/w*fx+dx) % fx; y = (np.arange(h)[:, None]/h*fy+dy) % fy
    x, y = np.broadcast_arrays(x, y); i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x-i, y-j; u, v = u*u*(3-2*u), v*v*(3-2*v); i %= fx; j %= fy; a, b = (i+1) % fx, (j+1) % fy
    return (T[j, i]*(1-u)+T[j, a]*u)*(1-v)+(T[b, i]*(1-u)+T[b, a]*u)*v
def fbm(w, h, fx, fy, seed, k=5, r=.5, dx=0, dy=0): s = sum(r**i for i in range(k)); return sum(noise(w, h, fx*2**i, fy*2**i, seed+i, dx*2**i, dy*2**i)*r**i for i in range(k))/s
def st(a): return np.clip((a-a.mean())/(a.std()*4)+.5, 0, 1)
def ramp(t, *C): C = np.array(C, float); p = np.linspace(0, 1, len(C)); return np.stack([np.interp(t, p, C[:, i]) for i in range(3)], -1)
def save(name, a, q=86): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT/f"{name}.jpg", quality=q, optimize=True)
def wood(name, C, seed, w=1024, h=512, rings=7, pores=.5):
    warp = fbm(w, h, 2, 4, seed+90, 3)-.5; a = fbm(w, h, 1, 5, seed, 3, .45, warp*.9, warp*1.2); t = np.abs(((a*rings) % 2)-1); f = fbm(w, h, 6, 90, seed+20, 3, .7, 0, warp*3); g = fbm(w, h, 24, 256, seed+30, 2, .6); tone = fbm(w, h, 1, 6, seed+50, 2)
    k = .5+(st(.30*t+.40*st(f)+.30*st(tone))-.5)*.72; c = ramp(k, *C); p = np.clip((st(g)-.70)*5, 0, 1)[..., None]*pores; save(name, c*(1-p*.30)*(.92+.16*st(tone))[..., None])
def speck(name, C, seed, f=(3, 5), n=512, grain=.25, fine=128, q=84):
    a = st(fbm(n, n, f[0], f[1], seed, 6, .62)); g = st(noise(n, n, fine, fine, seed+40)+.6*noise(n, n, n//2, n//2, seed+41)); save(name, ramp(a, *C)*(1-grain/2+grain*g)[..., None], q)
def cloth(name, C, seed, n=512, t=40):
    y, x = np.mgrid[0:n, 0:n]/n*t; o = (np.floor(x)+np.floor(y)) % 2; fx, fy = x % 1, y % 1; k = np.where(o == 0, np.sin(np.pi*fy)*(.72+.28*np.sin(np.pi*fx)), np.sin(np.pi*fx)*(.72+.28*np.sin(np.pi*fy)))**.55
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); r = np.random.default_rng(seed); yarn = np.where(o == 0, r.random(t)[j], r.random(t)[i]); f = noise(n, n, 200, 200, seed); save(name, np.array(C)*(.58+.42*k+.13*(yarn-.5)+.16*(f-.5))[..., None]*1.08, 80)
if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    wood("wood", ((126, 84, 50), (170, 122, 78), (200, 154, 106)), 1); wood("wood_red", ((74, 31, 17), (128, 62, 36), (170, 94, 56)), 21); wood("wood_dark", ((44, 25, 16), (84, 53, 34), (122, 84, 58)), 2); wood("wood_light", ((178, 142, 98), (214, 182, 138), (234, 208, 168)), 3, pores=.3); wood("bamboo", ((160, 126, 62), (200, 170, 100), (222, 196, 130)), 4, 512, 128, 2, .25)
    speck("stone", ((138, 136, 130), (164, 162, 156), (172, 170, 164), (190, 188, 181)), 5, (4, 5), grain=.24); speck("concrete", ((150, 149, 146), (176, 175, 172), (192, 191, 188)), 6, (2, 2), grain=.12); speck("brick", ((112, 62, 48), (152, 88, 70), (182, 116, 94)), 7, grain=.3); speck("tile", ((46, 49, 53), (68, 72, 76), (94, 97, 100)), 8, grain=.22)
    speck("hide", ((196, 164, 116), (218, 194, 152), (230, 211, 174)), 9, (5, 5), grain=.06); speck("bronze", ((58, 74, 62), (98, 96, 72), (116, 104, 74), (142, 122, 82)), 17, (4, 4), grain=.16); speck("soil", ((38, 27, 20), (72, 54, 42), (108, 86, 68)), 10, (12, 12), grain=.7, fine=90); speck("ceramic", ((84, 56, 40), (120, 84, 62), (146, 106, 80)), 11, (3, 3), grain=.1); speck("leaf", ((54, 92, 44), (76, 118, 62), (104, 146, 82)), 12, (2, 8), 256, .12, 32)
    n = 512; p = np.random.default_rng(13).random((34, 34, 2)); y, x = np.mgrid[0:n, 0:n]/n*34; i, j = np.floor(y).astype(int), np.floor(x).astype(int); D = [(i+a+p[(i+a) % 34, (j+b) % 34, 0]-y)**2+(j+b+p[(i+a) % 34, (j+b) % 34, 1]-x)**2 for a in (-1, 0, 1) for b in (-1, 0, 1)]; D = np.sqrt(np.sort(D, 0)); e = np.clip((D[1]-D[0])*3, 0, 1); save("leather", ramp(st(fbm(n, n, 3, 3, 14)), (98, 56, 32), (130, 80, 50), (156, 100, 66))*(.76+.28*e)[..., None], 80)
    cloth("fabric", (142, 146, 150), 15); cloth("fabric_warm", (186, 160, 130), 16); y, x = np.mgrid[0:128, 0:128]/128; save("rope", np.array((130, 28, 36))*(.55+.5*np.abs(np.sin(np.pi*4*(x+y))))[..., None])
    print({f.name: f.stat().st_size//1024 for f in sorted(OUT.glob("*.jpg"))})
