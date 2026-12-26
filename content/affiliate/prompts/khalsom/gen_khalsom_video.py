import sys, importlib.util
spec = importlib.util.spec_from_file_location("k", "/tmp/claude-0/s/692301377471/scratchpad/kurung/gen_khalsom.py")
OUT = sys.argv[1]; sys.argv = [sys.argv[0], "/dev/null"]
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

RULE = """NO-FACE RULE (highest priority, overrides everything): this is a faceless product video. The top edge of the frame must always sit at or below the model's chin. The face, chin, lips, nose, eyes, hair and head must NEVER appear in any frame, not even for one frame, not during camera movement, not in mirrors, glass, reflections or shadows. If any movement would bring the face into view, the camera tilts down instead. Only the lower drape of the hijab over the chest may be visible."""
STILL = """MODEL MOVEMENT: the model stays almost completely still for the whole clip: a calm, modest standing pose, only natural subtle breathing and at most one tiny, slow hand adjustment. No walking, no turning, no posing, no swaying, no hair or hijab flicking."""
CAM = """CAMERA MOVEMENT RULE: NO zoom in, NO zoom out, NO push-in, NO pull-back, NO dolly toward or away from the model, NO crane, NO swoop. Focal length and framing size stay constant for the whole clip. Allowed only: a slow sideways slide parallel to the model, a slow short arc at a constant distance, a slow vertical tilt with the camera fixed in place, or a fully locked-off static camera. Movement should feel like a calm human operator on a gimbal, slow and natural, never mechanical."""
FID = """GARMENT FIDELITY: reproduce the reference garment exactly: same colour, same shantung sheen, same cut, same scalloped embroidery ONLY on the cuffs and the top hem. Do not add or move embroidery, lace, beads, sequins, belts, prints or layers. The colour must not shift between frames and the fabric must move naturally, never morph or flicker."""
TECH = """TECHNICAL: vertical 9:16, 8 seconds, photorealistic live-action, premium Malaysian fashion lookbook shot on a cinema camera, 24fps, natural motion blur, shallow depth of field with the garment always sharp. No text, captions, colour labels, logos, watermarks or price tags. No music notes or UI."""
NEG = """AVOID: face, chin, lips, eyes, hair, head, face reflection, extra people, walking, spinning, dramatic movement, zoom, push-in, extra or fused fingers, deformed hands, colour shift, changing embroidery, embroidery on the chest, satin plastic shine, see-through fabric, tight fit, short sleeves, skirt slit, bare skin, text, logo, watermark, cartoon, 3D render look."""

SHOTS = [
 ("1", "arch", "Locked-off full outfit (main clip)", "Lens 50mm, camera at chest height on a tripod, fully static. Framed from just below the chin down to the shoes, model centred and facing the camera, hands lightly clasped at hip level. 0-8s: nothing moves except soft natural breathing and the gentle drape of the fabric; at about 5s the model slowly relaxes her clasped hands slightly. The whole top, embroidered hem, kain and shoes stay in frame."),
 ("2", "house", "Slow side slide", "Lens 50mm, camera at chest height, constant distance about 2.5 m. 0-8s: the camera slides slowly and steadily from left to right, parallel to the still model, framed from just below the chin to the shoes. The wooden-house background shifts with gentle parallax; framing size never changes."),
 ("3", "arch", "Embroidered hem glide", "Lens 100mm macro, fixed close distance to the fabric. 0-8s: the camera glides slowly sideways along the front of the top's hem at hip level, the fine scalloped embroidery passing through the frame in sharp focus, plain kain below, shantung slub texture visible. No face, no hijab in frame."),
 ("4", "court", "Tilt up from shoes", "Lens 50mm, camera fixed in place at knee height about 2 m in front of the model. 0-2s: on the cream pointed heels and the kain hem. 2-7s: the camera only tilts slowly upward along the straight kain, the embroidered top hem and the front of the top. 7-8s: it stops with the top edge of the frame at the lower hijab drape, before the chin."),
 ("5", "house", "Cuff detail (static)", "Lens 100mm macro, camera locked off. Close-up of one sleeve cuff with its fine scalloped embroidery, the hand resting lightly on the front of the top at waist level. 0-8s: soft window light; the fingers relax very slightly once. No face, no hijab in frame."),
 ("6", "raya", "Slow short arc", "Lens 50mm, camera at chest height, constant distance about 2.5 m. 0-8s: the camera moves in a slow 45-degree arc from the model's front to her three-quarter side while she stands still beside the Raya table, framed from just below the chin to the shoes, showing the A-line flare of the top and the straight kain. Framing size never changes."),
]

def prompt(c, s):
    key, cname, cdesc, emb = c
    num, env, title, comp = s
    return "\n\n".join([f"Create an 8-second faceless fashion product video of a Malaysian baju kurung, using the attached reference image (ref_{key}.jpg) as the exact garment.", RULE, "SHOT AND CAMERA: " + comp, STILL, k.garment(cname, cdesc, emb), FID, k.BODY, k.ENV[env], k.LIGHT, CAM, TECH, NEG])

L = ["# Khalsom Kurung Pahang: Omni video prompts (faceless, minimal movement, no zoom)", "",
"## Cara guna",
"1. Upload gambar rujukan TANPA MUKA ikut warna (ref_champagne.jpg dan lain-lain, dalam folder Drive AFF05_KHALSOM). Guna sebagai rujukan, BUKAN frame pertama.",
"2. Satu prompt = satu klip 8 saat. Salin keseluruhan blok.",
"3. Jimat kredit: buat klip 1 untuk 3–4 warna dulu, tambah klip 3 (sulaman hem) untuk 1 warna. 4–5 klip dah cukup untuk video 30–40 saat.",
"4. Buang klip yang ada walau satu frame muka, warna berubah atau sulaman lain dari produk.",
"5. Cadangan susunan: champagne 3 -> champagne 1 -> sage green 1 -> lilac 2 -> dark blue 1 -> burgundy 4 -> fuchsia pink 6.", ""]
for c in k.COLOURS:
    L += ["", "---", "", f"## {c[1]} (rujukan: ref_{c[0]}.jpg)", ""]
    for s in SHOTS:
        L += [f"### {c[1]} {s[0]}: {s[2]}", "```", prompt(c, s), "```", ""]
L += ["", "---", "", "## Tukar persekitaran (ganti perenggan SETTING)", ""]
for kk, v in k.ENV.items():
    L += [f"**{kk}**", "```", v, "```", ""]
open(OUT, "w", encoding="utf-8").write("\n".join(L))
print(len(k.COLOURS)*len(SHOTS), "prompts", sum(len(prompt(c,s)) for c in k.COLOURS for s in SHOTS)//42, "avg")
