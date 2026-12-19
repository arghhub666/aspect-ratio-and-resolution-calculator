# Aspect Ratio and Resolution Calculator

[![CI](https://github.com/arghhub666/aspect-ratio-and-resolution-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/arghhub666/aspect-ratio-and-resolution-calculator/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Agensi](https://img.shields.io/badge/Agensi-free_skill-7c3aed)](https://agensi.io/skills/aspect-ratio-and-resolution-calculator)

A free AI-agent skill that works out exact video and image sizes
before you export. It gives the aspect ratio of a resolution, finds
the missing width or height for 9:16, 16:9, 1:1, or 4:5, and
calculates crop and padding sizes with the cost stated: pixels kept,
bars added, and a warning when a crop throws away too much.

It also lists safe platform sizes, such as 1080x1920 for vertical
short video and 1280x720 for thumbnails, and rounds dimensions to
even numbers so H.264 and H.265 encoders accept them.

## Try it

The skill is free on Agensi:
https://agensi.io/skills/aspect-ratio-and-resolution-calculator

## Example

Cropping 1920x1080 landscape footage to 9:16 gives 608x1080 and
keeps only 31.7% of the pixels, so the skill warns about softness
before you export. Padding the same frame to 9:16 gives a
1920x3414 canvas that the picture fills 31.6% of. Neither is good
from landscape footage, and the skill says so plainly.

## Honest limits

This calculates sizes; it does not edit or export media. Platform
sizes are safe working values, and platforms change their limits,
so check official help pages for hard maximums.

## What's inside

This repository contains the complete free skill package:

- `SKILL.md`
- `scripts/aspect.py`
- `references/platform-sizes.md`
- `LICENSE` - MIT License
- `.github/workflows/ci.yml` - automated checks that run on every push

The same skill is also listed for free on Agensi: https://agensi.io/skills/aspect-ratio-and-resolution-calculator

## License

[MIT](LICENSE). Copyright (c) 2026 ARGH.
