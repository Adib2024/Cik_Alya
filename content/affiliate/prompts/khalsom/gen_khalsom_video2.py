import sys, importlib.util
OUT = sys.argv[1]
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s)
    a = sys.argv; sys.argv = [a[0], "/dev/null"]; s.loader.exec_module(m); sys.argv = a; return m
v = load("v", "/tmp/claude-0/s/692301377471/scratchpad/kurung/gen_khalsom_video.py")
k = v.k
COLS = [c for c in k.COLOURS if c[0] not in ("champagne", "wine_purple")]

GARDEN = """SETTING: a calm Malaysian garden in the early morning: a clean light-grey stone path, neatly trimmed green grass, frangipani trees with white-yellow flowers, low hedges, a wooden bench, soft dew, a few fallen frangipani petals on the path. Background softly out of focus. No other people."""
ENV = dict(k.ENV, garden=GARDEN)

STILL = v.STILL
WALK = """MODEL MOVEMENT: the model walks slowly and calmly at a natural, modest pace (about half normal walking speed), arms relaxed at her sides, small steps, posture upright. No turning, no spinning, no posing, no swaying hips, no hair or hijab flicking. The skirt moves naturally with each step."""
SMALL = """MODEL MOVEMENT: only one small, slow, natural movement as described in the shot; otherwise completely still."""
CAM = """CAMERA MOVEMENT RULE: NO zoom in, NO zoom out, NO push-in, NO pull-back, NO crane, NO swoop. Focal length and framing size stay constant for the whole clip. When the model walks, the camera travels with her at exactly the same distance so her size in frame never changes. Allowed only: a slow sideways tracking move parallel to the model, following at a constant distance, a slow vertical tilt with the camera fixed in place, or a locked-off static camera. Movement should feel like a calm human operator on a gimbal, never mechanical."""
TOPRULE = """OVERHEAD NO-FACE RULE: because the camera is high, it must be positioned BEHIND or directly ABOVE the lower body so the face can never be seen. The head and the top of the hijab must stay out of frame; only the back drape of the hijab over the shoulders may appear."""

SHOTS = [
 ("G1", "garden", WALK, "Garden walk, side tracking", "Lens 50mm, camera at chest height about 3 m to the model's side. 0-8s: the model walks slowly from left to right along the stone path; the camera tracks sideways alongside her at the same speed and constant distance, framed from just below the chin down to the shoes. Frangipani trees pass softly in the background."),
 ("G2", "garden", WALK, "Garden walk, from behind", "Lens 50mm, camera at chest height about 2.5 m behind the model. 0-8s: the model walks slowly away along the stone path; the camera follows at exactly the same distance, framed from the shoulders down to the shoes, showing the back of the top, the scalloped hem across the back and the kain moving with each step. Only the back drape of the hijab is visible, never the head."),
 ("G3", "garden", WALK, "Garden walk, low angle feet", "Lens 35mm, camera low near the ground at the side of the path, tracking sideways at constant distance. Framed from the knees down: the ankle-length kain hem and the cream pointed heels taking slow, small steps on the stone path, a few frangipani petals on the ground. No upper body, no face."),
 ("G4", "garden", STILL, "Garden standing, slow arc", "Lens 50mm, camera at chest height, constant distance about 2.5 m. The model stands still beside a frangipani tree. 0-8s: the camera moves in a slow 45-degree arc from her front to her three-quarter side, framed from just below the chin to the shoes. Framing size never changes."),
 ("T1", "garden", WALK, "High angle from behind (kamera atas)", "Lens 35mm, camera fixed high above and slightly behind the model (about 3 m high), looking down at the path. 0-8s: the model walks slowly away from the camera along the stone path; the camera stays locked off and only tilts down very slightly to keep her in frame. Shows the back drape of the hijab over the shoulders, the back of the top, the scalloped hem and the kain against the grey stone and green grass. The head and face are never visible."),
 ("T2", "garden", SMALL, "Top-down seated (kamera atas)", "Lens 35mm, camera locked off directly overhead, looking straight down. The model sits on the wooden garden bench; the frame shows only from her lap down: hands resting on the lap with the embroidered cuffs visible, the scalloped hem of the top over her knees, the kain falling to the shoes, and frangipani petals on the bench. At about 4s her fingers relax slightly once. The chest, head and face are completely out of frame."),
 ("C1", "garden", SMALL, "Close-up: hem and hand", "Lens 100mm macro, camera locked off. Close-up at hip level of the top's scalloped embroidered hem over the kain. At about 3s the model's hand gently smooths the hem once, slowly. Shantung slub texture and fine embroidery in sharp focus. No face, no hijab in frame."),
 ("C2", "house", SMALL, "Close-up: cuff adjust", "Lens 100mm macro, camera locked off. Close-up of one sleeve cuff with its fine scalloped embroidery; the other hand slowly straightens the cuff once at about 3s, then rests. Soft window light. No face, no hijab in frame."),
 ("C3", "garden", STILL, "Close-up: fabric sheen in breeze", "Lens 85mm, camera slides slowly sideways at a constant close distance along the side of the top and upper kain at waist level. A very light morning breeze moves the fabric slightly, showing the gentle lustre and slub texture of the shantung. No face, no hijab in frame."),
 ("C4", "garden", SMALL, "Close-up: one small step", "Lens 85mm, camera locked off low at shin height. Close-up of the kain hem and cream pointed heels on the stone path; at about 3s the model takes one small, slow step forward and stops. A frangipani petal lies beside the shoe. No upper body, no face."),
]

def prompt(c, s):
    key, cname, cdesc, emb = c
    code, env, move, title, comp = s
    parts = [f"Create an 8-second faceless fashion product video of a Malaysian baju kurung, using the attached reference image (ref_{key}.jpg) as the exact garment.", v.RULE]
    if code.startswith("T"): parts.append(TOPRULE)
    parts += ["SHOT AND CAMERA: " + comp, move, k.garment(cname, cdesc, emb), v.FID, k.BODY, ENV[env], k.LIGHT, CAM, v.TECH, v.NEG.replace("walking, ", "running, fast walking, ")]
    return "\n\n".join(parts)

L = ["# Khalsom tambahan: taman, kamera atas, close-up (5 warna, tanpa muka, tanpa zoom)", "",
"Champagne dan wine purple dah siap, jadi fail ni untuk dark blue, fuchsia pink, burgundy, sage green dan lilac sahaja.", "",
"## Cara guna",
"1. Upload gambar rujukan TANPA MUKA ikut warna (dalam folder Drive AFF05_KHALSOM). Satu prompt = satu klip 8 saat.",
"2. Kamera atas (T1, T2): kamera di belakang atau tepat atas badan bawah, jadi muka memang tak masuk frame. Buang klip yang ada walau sekilas kepala atau muka.",
"3. Jalan di taman (G1–G3): jalan perlahan sahaja; kamera ikut pada jarak sama, jadi saiz badan tak berubah (bukan zoom).",
"4. Jimat kredit: pilih 1 shot taman + 1 kamera atas + 1 close-up untuk 2–3 warna dulu.",
"5. Cadangan susunan video 10–15 saat: C1 (sage green) -> G1 (lilac) -> T1 (dark blue) -> G3 (burgundy) -> C4 (fuchsia pink).", "",
"Kod shot: G = taman, T = kamera atas, C = close-up."]
for c in COLS:
    L += ["", "---", "", f"## {c[1]} (rujukan: ref_{c[0]}.jpg)", ""]
    for s in SHOTS:
        L += [f"### {c[1]} {s[0]}: {s[3]}", "```", prompt(c, s), "```", ""]
open(OUT, "w", encoding="utf-8").write("\n".join(L))
print(len(COLS) * len(SHOTS), "prompts")
