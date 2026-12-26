import sys, importlib.util
s = importlib.util.spec_from_file_location("k", "/tmp/claude-0/s/692301377471/scratchpad/kurung/gen_khalsom.py")
a = sys.argv; sys.argv = [a[0], "/dev/null"]; k = importlib.util.module_from_spec(s); s.loader.exec_module(k); sys.argv = a
COLS = [c for c in k.COLOURS if c[0] not in ("champagne", "wine_purple")]
def p(c):
    key, cname, cdesc, emb = c
    return f"""Use the attached reference image (ref_{key}.jpg) as the exact garment. Create ONE continuous 8-second faceless fashion video, vertical 9:16, photorealistic, no cuts.

NO FACE (highest priority): the face, chin, lips, eyes, hair and head must never appear in any frame, not even during movement or in reflections. The top edge of the frame always stays below the chin; only the lower drape of the cream hijab over the chest may show.

GARMENT: the "Khalsom" baju kurung Pahang in {cname} ({cdesc}). Shantung silk with a soft natural sheen and fine slub texture, not satin-glossy. Top: high round neckline, no collar, no buttons, loose A-line to just above the knee, long straight sleeves. Fine scalloped embroidered edging in {emb} ONLY on the sleeve cuffs and the top hem. Plain straight ankle-length kain in the same colour. Cream pointed low heels. Copy the reference exactly; do not change the colour or add lace, beads, prints or belts.

SETTING: calm Malaysian garden in soft morning daylight (about 5500K): light-grey stone path, green grass, frangipani trees with white flowers, a few petals on the path, background softly blurred. No other people.

MOVEMENT: the model stands almost still on the path, hands lightly clasped at hip level, only natural breathing and a light breeze moving the fabric.

CAMERA (one smooth move, NO zoom in/out, NO push-in, NO pull-back, constant distance and focal length, 50mm):
0-2s: starts low at shin height on the kain hem and cream heels.
2-6s: the camera slowly tilts up and drifts gently sideways, passing the scalloped embroidered hem and one embroidered cuff in sharp focus.
6-8s: settles at chest height showing the full outfit from just below the chin to the shoes, then holds still.

AVOID: face, chin, hair, head, extra people, zoom, walking, spinning, deformed hands or extra fingers, colour shift, embroidery on the chest, plastic satin shine, see-through fabric, tight fit, bare skin, text, logo, watermark."""
L = ["# Khalsom: SATU prompt untuk SATU gambar (5 warna = 5 klip)", "",
"Upload gambar rujukan warna tu (ref_<warna>.jpg, dalam folder AFF05_KHALSOM), tampal prompt, generate sekali. Satu klip 8 saat merangkumi kasut, sulaman dan baju penuh dalam satu gerakan kamera.", ""]
for c in COLS: L += ["---", "", f"## {c[1]} (ref_{c[0]}.jpg)", "```", p(c), "```", ""]
open(a[1], "w", encoding="utf-8").write("\n".join(L)); print(len(p(COLS[0])), "chars each")
