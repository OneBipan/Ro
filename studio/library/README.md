# Library: what approved videos taught the studio
- looks.json: per set type (e.g. "shopInt", "houseInt", "shopExt:night") the colour/light correction learned by matching the reference: {exposure, tint[r,g,b], sat, from:[jobs], n}. New jobs start from these; a job's own grade.json (from its reference match) still wins per shot.
- approved/<job>/: the approved job's film.js, grade.json and match.json, kept as examples of framing and staging.
Written only by the approve workflow after the user approves a video.
