# Aspect Ratio and Resolution Calculator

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
