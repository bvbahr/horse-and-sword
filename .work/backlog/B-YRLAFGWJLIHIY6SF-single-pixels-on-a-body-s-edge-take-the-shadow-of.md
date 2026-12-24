---
created: 2026-12-24
---

# B-YRLAFGWJLIHIY6SF Single pixels on a body's edge take the shadow of a place metres away

## Why
On the edge of a body seen side-on, a sample of the picture is covered while the pixel's middle lies off the face, and the place where the shadow map is read is carried on along the face to a point metres away. The pixel then takes the shadow of whatever stands there. It shows as single wrong pixels on silhouettes, at most 10 of 255 off and up to 15 in a row, in 5 of about 14,200 pictures compared, and as a difference between two builds of which one draws fewer bodies out of view.

## Done-when
- The shadow's place in the shaders is interpolated within the covered sample (`centroid` on `light_clip`), and pictures with and without the bodies out of view are equal

## Notes
- Found by the review of the cheaper frame (2026-12-24), which tried it: gore and sunbreak come out equal then, and so do 3,530 other pictures. Patch and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/frame-cost-review/evidence.
- It changes the look at edges slightly, so the pictures want a look before it lands.
