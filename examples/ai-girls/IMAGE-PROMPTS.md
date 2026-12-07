# 插圖生成紀錄

使用內建 `image_gen` 分別生圖，採單角色、簡潔背景。GPT 與 Claude 使用本對話中使用者提供的圖片作為身份參考；DeepSeek 與 Gemini 延續初版角色設計。角色題材參考 [AI 娘圖鑑](https://genderswapai.com/zh-TW/ai-gijinka)，角色造型原型涉及 ZipZipPipe 等創作者，DeepSeek 原角色為上善无形。

## deepseek.png

```text
Use case: illustration-story. Asset type: a single square character illustration for a real Chinese LaTeX report's four-panel figure. The attached image is a CHARACTER IDENTITY AND DRAWING STYLE REFERENCE only. Make a NEW solo illustration of exactly one adult woman: the leftmost blue-haired whale girl, DeepSeek. Preserve her deep blue hair fading to turquoise, whale fin hair accessories and black-and-white maid dress from the reference. Show her holding one small white bowl of rice with both hands, lightly smiling, a small whale tail peeking beside her.
Style: polished Japanese anime illustration, elegant clean line art, delicate cel shading, restrained details, match the reference character's face, hair, accessories and outfit. Framing: square 1:1 canvas, centered head-to-waist portrait, entire head, ears, horns, hair ornaments and both hands fully inside frame with generous white margins; same scale across a four-character academic figure. Background: perfectly plain warm off-white (#faf9f6), no texture, no scenery, no classroom, no furniture, no table, no plants, no window, no chalkboard, no decorative frame, no colored panels. Include only this character and the specified small handheld prop. No other people or cropped fragments of other characters. No letters, no captions, no logos, no watermarks. Keep modest fully clothed design and clear appealing expression.
```

## gpt.png

```text
Use case: identity-preserve. Create a polished square solo anime character illustration for an academic LaTeX report. The two attached user reference images are DISTINCT CHARACTERS: the tall WHITE-HAIRED DRAGON WOMAN is the GPT identity reference; the ORANGE-HAIRED WOMAN is Claude and must NOT appear in this image.
Recreate only GPT with high fidelity to the user's white dragon reference. Preserve her lavender/purple eyes (NOT gold), long flowing white hair with a central ahoge and wispy bangs, two large segmented scaly pale dragon horns, pointed elf-like ears, silver looped knot-shaped ornaments, elegant white and pale-lavender Chinese qipao-inspired halter dress with lace-up chest detail and detached flowing sleeves, pale lavender membranous dragon wings, and a thick white scaled dragon tail. Match the reference's cool silver-white palette, facial proportions and quiet slightly serious expression. No gold trim or gold jewelry, no maid outfit. Keep signature dark silver looped-knot ornament shapes on dress/accessories.
Centered square head-to-upper-thigh portrait, complete horns and head visible with generous margins, wing and tail peeking naturally behind her, both hands anatomically natural. She holds a small plain ivory notebook and a pen as an academic prop, without obscuring important dress details. Plain solid white background with NO scenery, no furniture, no texture, no borders, no text or watermark. Crisp delicate line art, soft clean cel shading, premium Japanese character design finish, fully clothed adult woman. Render ONE character only, not a collage or reference sheet.
```

## claude.png

```text
Use case: identity-preserve. Create a polished square solo anime character illustration for an academic LaTeX report. The two attached user reference images are DISTINCT CHARACTERS: the ORANGE-HAIRED WOMAN HOLDING A BOOK is the Claude identity reference; the WHITE-HAIRED DRAGON WOMAN is GPT and must NOT appear in this image.
Recreate only Claude with high fidelity to the user's orange-haired reference, retaining the actual clothing design rather than making up a maid costume. Very long flowing copper-orange hair, gentle face, dark floral hair ornament and prominent black bow at the side of her head. Victorian/Lolita scholarly outfit: high-neck ivory blouse with delicate lace trim and full long sleeves, fitted black corset waist, voluminous ivory pleated skirt with asymmetrical burnt-orange panels, dark black underskirt, detailed ivory lace edging, small floral and ribbon embellishments. Hold an open dark hardback academic book near her chest. Calm studious expression. No animal ears, no dragon features, no maid headband.
Centered square head-to-upper-thigh portrait, complete head and hair ornament visible with generous margins, show the waist and upper skirt to preserve the distinctive black-and-orange outfit. Both hands anatomically natural. Plain solid white background, NO scenery, no furniture, no texture, no borders, no text or watermark. Crisp delicate line art, soft clean cel shading, premium Japanese character design finish, fully clothed adult woman. Render ONE character only, not a collage or reference sheet.
```

## gemini.png

```text
Use case: illustration-story. Asset type: a single square character illustration for a real Chinese LaTeX report's four-panel figure. The attached image is a CHARACTER IDENTITY AND DRAWING STYLE REFERENCE only. Make a NEW solo illustration of exactly one adult woman: the rightmost blue-violet-haired cat girl, Gemini. Preserve her long blue-violet hair, cat ears and tail, small star hair ornament, one golden eye and one magenta eye, white and purple dress from the reference. Show her delicately holding one chocolate-chip cookie near her face, slightly playful innocent expression.
Style: polished Japanese anime illustration, elegant clean line art, delicate cel shading, restrained details, match the reference character's face, hair, accessories and outfit. Framing: square 1:1 canvas, centered head-to-waist portrait, entire head, ears, horns, hair ornaments and both hands fully inside frame with generous white margins; same scale across a four-character academic figure. Background: perfectly plain warm off-white (#faf9f6), no texture, no scenery, no classroom, no furniture, no table, no plants, no window, no chalkboard, no decorative frame, no colored panels. Include only this character and the specified small handheld prop. No other people or cropped fragments of other characters. No letters, no captions, no logos, no watermarks. Keep modest fully clothed design and clear appealing expression.
```
