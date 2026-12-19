---
name: aspect-ratio-and-resolution-calculator
description: Work out aspect ratios and resolutions for video and images, including the missing side for a target ratio, crop and padding sizes for 9:16, 16:9, 1:1, and 4:5, safe platform sizes for vertical video and thumbnails, and even dimensions for video encoders. Use when a creator is reframing footage, setting an export size, or checking what a crop will cost.
---

# Aspect Ratio and Resolution Calculator

Wrong sizes cause the usual damage: a video stretched out of shape,
black bars nobody planned, or a crop that throws away most of the
picture. This skill does the arithmetic first, with a small script so
the numbers are exact, and says plainly what each choice costs.

## When to use it

- A creator has footage in one shape and needs it in another, for
  example landscape 1920x1080 for a vertical 9:16 short.
- An export dialog asks for width and height and only one is known.
- A thumbnail, cover, or post needs a size that will not be cropped
  by the platform in a bad place.
- An encoder rejects a size, often because a side is an odd number.

## What you need from the user

- The starting resolution, if there is one, as width x height.
- The target: a ratio (9:16, 16:9, 1:1, 4:5), a platform, or one
  known side.
- Whether they would rather crop (lose picture, fill the frame) or
  pad (keep everything, accept bars). If they do not know, show both
  costs and recommend one.

## Step 1: Run the calculator

Use the included script. It needs nothing beyond Python 3.

```bash
python3 scripts/aspect.py ratio 1080x1920
python3 scripts/aspect.py size --ratio 9:16 --width 1080
python3 scripts/aspect.py crop 1920x1080 --to 9:16
python3 scripts/aspect.py pad 1920x1080 --to 9:16
python3 scripts/aspect.py presets
```

If you cannot run the script, do the same arithmetic by hand and show
it: height = width x ratio height / ratio width, and the reverse for
width. Never present a size you have not calculated.

## Step 2: Give the answer with its cost

Always report three things: the size to use, what it does to the
picture, and the alternative.

Worked example. Input: "I shot 1920x1080, I need a vertical short."

Output:

- Crop to 9:16 gives 608x1080, centered. That keeps only 31.7% of
  the pixels and cuts 1312px of width, so anything near the left or
  right edge is gone. Upscaling that crop to 1080x1920 will look
  soft.
- Padding to 9:16 gives a 1920x3414 canvas where the picture fills
  31.6%, which means very large bars. Scaled to 1080 wide that is a
  small picture in the middle of the screen.
- Recommendation: neither is good from this footage. If the subject
  stays near the center, crop and accept the softness, or reframe
  with a blurred background fill. Next time, shoot vertical or keep
  the subject in the center third.

That kind of honest warning is the point of the skill. A crop that
keeps under about 60% of the pixels deserves a warning every time.

## Step 3: Use safe platform sizes

Common working sizes, also printed by the `presets` command. Full
notes are in `references/platform-sizes.md`.

| Use | Ratio | Size |
| --- | --- | --- |
| Vertical short video (Reels, TikTok, Shorts) | 9:16 | 1080x1920 |
| Vertical short video, lighter export | 9:16 | 720x1280 |
| Landscape video, 1080p | 16:9 | 1920x1080 |
| Landscape video, 720p | 16:9 | 1280x720 |
| Square post | 1:1 | 1080x1080 |
| Portrait post | 4:5 | 1080x1350 |
| YouTube thumbnail | 16:9 | 1280x720 |

Platforms change their limits and re-encode uploads, so treat these
as safe working sizes, not guarantees. Export at or above the size
the platform displays; going far above it mostly buys a bigger file.

## Step 4: Keep video dimensions even

H.264 and H.265 with 4:2:0 chroma subsampling need even width and
height. A size like 1920x822.86 does not exist, and 1920x823 will be
rejected or quietly resized by many encoders. The script rounds to
even numbers by default, so 21:9 at 1920 wide becomes 1920x822. Use
`--any` only for still images where odd sizes are fine.

When rounding changes the ratio slightly, that is normal. A viewer
cannot see a one pixel difference; an encoder error is very visible.

## Ratios worth knowing

- 9:16 vertical, the short video standard.
- 16:9 landscape, televisions, YouTube, most screens.
- 1:1 square, safe everywhere, wastes vertical screen space.
- 4:5 portrait, the tallest common feed post, more screen than 1:1.
- 4:3 older video and some cameras; 3:2 many photo cameras.
- 21:9 ultrawide cinema style; check the platform before using it,
  since feeds will letterbox it.

A ratio like 683:384 from 1366x768 is really "about 16:9". Say so
instead of presenting the reduced fraction as if it were a standard.

## Troubleshooting

- **The export looks stretched.** The width and height were forced
  to a new ratio without cropping or padding. Recalculate with crop
  or pad; never stretch.
- **The encoder refuses the size.** A side is probably odd. Round
  both sides to even numbers.
- **The platform cropped my post.** The ratio was outside what the
  feed shows, often taller than 4:5 in a feed or wider than 16:9.
  Export at 4:5 or 1:1 for feeds, 9:16 for short video.
- **The crop looks soft.** The kept area was small and got upscaled.
  The calculator reports the percentage kept; under 60% usually
  shows. Shoot closer to the target shape next time.
- **Text near the edges disappears.** That is a safe zone problem,
  not a ratio problem. Keep text away from the edges and from where
  platform buttons sit.

## Honest limits

- This calculates sizes. It does not edit, crop, or export media.
- Platform sizes are working values that can change; check the
  platform help pages for hard limits.
- Percentages describe pixels kept or filled. Whether a crop still
  looks good depends on the shot, and only the creator can judge
  that from the actual frame.
