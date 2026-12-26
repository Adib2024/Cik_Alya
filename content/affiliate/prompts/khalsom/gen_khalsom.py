import sys
OUT = sys.argv[1]

COLOURS = [
 ("champagne", "Champagne", "warm champagne beige with a soft golden sheen", "tonal champagne / ivory"),
 ("wine_purple", "Wine Purple", "deep wine purple (dark plum-red)", "cream / pale silver"),
 ("dark_blue", "Dark Blue", "deep navy blue with a subtle blue-green iridescent sheen", "cream / pale silver"),
 ("fuchsia_pink", "Fuchsia Pink", "bright fuchsia magenta pink", "cream / pale silver"),
 ("burgundy", "Burgundy", "deep burgundy red", "cream / pale silver"),
 ("sage_green", "Sage Green", "pale sage green, soft grey-green", "tonal pale sage / ivory"),
 ("lilac", "Lilac", "pale lilac lavender", "tonal pale lilac / ivory"),
]

RULE = """NO-FACE RULE (highest priority): this is a faceless product photo. The top edge of the image must sit just below the chin. The face, chin, lips, nose, eyes and head must NOT appear anywhere in the image, including in mirrors, glass or reflections. Only the lower drape of the hijab over the chest may be visible. Never show hair."""

def garment(cname, cdesc, emb):
    return f"""GARMENT (copy the attached reference photo exactly): the "Khalsom" baju kurung Pahang two-piece set, colour {cname}: {cdesc}. Fabric: shantung silk with a soft lustrous sheen and a fine natural slub texture, crisp and lightly structured, NOT stretchy, NOT satin-glossy, NOT matte cotton. Top: high round neckline with no collar and no buttons, loose A-line cut that flares gently from the chest, hem falling to just above the knee, long straight sleeves to the wrist. The sleeve cuffs and the entire top hem have a fine scalloped embroidered edging in {emb} thread, small and delicate, exactly as in the reference; no other embroidery anywhere. Skirt (kain): plain, straight, ankle-length, same fabric and colour, no pattern. Hijab: plain cream satin, only its lower drape visible over the upper chest. Shoes: cream / white pointed-toe low heels. Do not add lace panels, beads, sequins, belts, brooches, pockets, prints or extra layers. Do not change the colour."""

BODY = """MODEL: one adult woman of average slim build, standing (or sitting where stated) in a calm, still, modest pose. Natural hands with five fingers each, short natural nails, no polish, no rings, no bracelets, no watch. No bare skin on arms, neck or legs; the sleeves cover the arms to the wrist."""

LIGHT = """LIGHTING: soft natural morning daylight from one side, about 5500K, diffused, gentle soft shadows, no harsh highlights, no orange tint. White balance must keep the garment colour exactly as in the reference; the shantung sheen should look soft and natural, not plastic."""

TECH = """OUTPUT: one single photorealistic image, vertical 9:16 aspect ratio, high resolution, like a premium Malaysian fashion brand lookbook shot on a full-frame camera, shallow depth of field, garment in sharp focus. No text, no logo, no watermark, no colour label, no price tag, no border, no collage."""

NEG = """AVOID: face, chin, lips, eyes, hair, head, face reflection, extra people, extra or fused fingers, deformed hands, wrong colour, changed embroidery, embroidery on the chest, satin plastic shine, see-through fabric, tight body-hugging fit, short sleeves, skirt slit, bare skin, text, logo, watermark, cartoon, 3D render look."""

ENV = {
 "arch": """SETTING: warm minimalist studio with two tall cream plaster arches, a textured terracotta-brown wall behind, soft beige drapery hanging to one side, a pair of rustic brown clay pots on the stone floor. Calm, warm, elegant.""",
 "house": """SETTING: interior of a traditional Malay wooden house, honey-brown carved timber wall panels, warm polished wooden floorboards, a cream Persian rug, a blue-and-white ceramic vase with fresh white flowers, tall wooden windows with soft garden light.""",
 "court": """SETTING: heritage Malay courtyard, cream marble floor, carved honey-brown wooden arches, white geometric lattice screen casting soft patterned shadows, large terracotta pots with green ferns and white jasmine.""",
 "raya": """SETTING: a Malay home on Hari Raya morning, wooden table with a cream lace cloth, woven ketupat and glass jars of kuih raya with red lids, unlit brass pelita on the window ledge, sheer white curtains glowing with daylight. Background softly out of focus.""",
}

SHOTS = [
 ("1", "arch", "Full-length front (main image)", "Camera at chest height, 50mm lens, framed from just below the chin down to the shoes, model centred, standing perfectly still, facing the camera, hands lightly clasped in front at hip level. The whole top, embroidered hem, kain and shoes are visible."),
 ("2", "house", "Three-quarter side view", "Camera at chest height, 50mm lens, model turned 45 degrees to her left, standing still with arms relaxed at her sides, framed from just below the chin down to the shoes, showing the gentle A-line flare of the top and the straight kain."),
 ("3", "court", "Back view", "Camera at chest height, 50mm lens, model standing still with her back to the camera, framed from the shoulders down to the shoes; the back of the hijab drape is visible but not the head. Shows the back of the top, the scalloped hem across the back and the straight kain."),
 ("4", "arch", "Detail: embroidered hem", "Close-up, 100mm macro lens, framed on the top's hem at hip level across the front: the fine scalloped embroidered edging in sharp focus over the plain kain below, shantung slub texture clearly visible. No face, no hijab in frame."),
 ("5", "house", "Detail: embroidered cuff and hand", "Close-up, 100mm macro lens, one relaxed hand resting lightly on the front of the top at waist level, the sleeve cuff with its fine scalloped embroidery in sharp focus, soft window light. No face, no hijab in frame."),
 ("6", "court", "Detail: shantung fabric sheen", "Close-up, 85mm lens, framed on the side of the top and the upper kain at waist level, soft daylight raking across the fabric to show the gentle lustre and fine slub texture of the shantung silk. No face, no hijab in frame."),
 ("7", "raya", "Seated pose", "Camera at seated chest height, 50mm lens, model sitting upright on a carved wooden chair beside the Raya table, hands resting on her lap, knees together, framed from just below the chin down to the shoes, showing how the top falls and the kain drapes to the ankles."),
 ("8", "raya", "Flat lay (no model)", "Top-down overhead shot, the top and kain folded neatly side by side on a cream linen table surface with a sprig of white jasmine and a small ketupat beside them, the scalloped embroidered hem and cuff visible on the folded top. No people, no hands."),
]

def prompt(c, shot):
    key, cname, cdesc, emb = c
    num, env, title, comp = shot
    parts = [f"Using the attached reference photo (ref_{key}.jpg) of this exact baju kurung, create a new photorealistic product image.", RULE if num != "8" else "No people in this image.", "COMPOSITION: " + comp, garment(cname, cdesc, emb)]
    if num != "8": parts.append(BODY)
    parts += [ENV[env], LIGHT, TECH, NEG]
    return "\n\n".join(parts)

L = ["# Khalsom Kurung Pahang: Nano Banana image prompts (faceless)", "",
"## Cara guna",
"1. Dalam Gemini (Nano Banana), upload gambar rujukan TANPA MUKA yang betul warnanya: ref_champagne.jpg, ref_wine_purple.jpg, ref_dark_blue.jpg, ref_fuchsia_pink.jpg, ref_burgundy.jpg, ref_sage_green.jpg, ref_lilac.jpg (dalam folder Drive yang sama).",
"2. Salin SATU prompt penuh. Satu prompt = satu gambar.",
"3. Jimat kredit: buat dulu gambar 1 (full-length) untuk 7 warna = 7 gambar. Lepas tu tambah 4, 5, 6 (detail) untuk 1–2 warna sahaja. Itu dah cukup untuk slideshow 30 saat.",
"4. Kalau muka masih keluar, balas dalam chat yang sama: \"Crop this image so the face and chin are completely out of frame. Keep everything else exactly the same.\"",
"5. Kalau warna atau sulaman berubah, balas: \"Make the garment exactly match the reference photo: same colour, same scalloped embroidery only on the cuffs and hem. Change nothing else.\"",
"6. Semak setiap gambar dengan gambar asal. Buang gambar yang baju dia lain dari produk sebenar.",
"7. Simpan gambar dalam folder Drive AFF05_KHALSOM dengan nama warna_nombor, contoh champagne_1.jpg, sage_green_4.jpg. Saya akan jadikan slideshow video 9:16 (tanpa zoom).", ""]
for c in COLOURS:
    L += ["", "---", "", f"## {c[1]} (rujukan: ref_{c[0]}.jpg)", ""]
    for s in SHOTS:
        L += [f"### {c[1]} {s[0]}: {s[2]}", "```", prompt(c, s), "```", ""]
L += ["", "---", "", "## Tukar persekitaran (ganti perenggan SETTING)", ""]
for k, v in ENV.items():
    L += [f"**{k}**", "```", v, "```", ""]
open(OUT, "w", encoding="utf-8").write("\n".join(L))
print(len(COLOURS) * len(SHOTS), "prompts", sum(len(prompt(c, s)) for c in COLOURS for s in SHOTS) // 56, "avg chars")
