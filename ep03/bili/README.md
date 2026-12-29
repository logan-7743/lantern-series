# Episode 3: Bilibili / Xiaohongshu soft cut

A softer version of episode 3 for platform review. The full TV-14 cut in `ep03/scene1..5` is not touched: nothing here writes inside those folders.

Same timing, audio, music, shots and order as the full cut. Three things differ:

1. **Blood.** Logan's nosebleed and the blood on his lips, teeth and chin are recoloured on the drawings (not blurred on the video): a short dark-brown dried trace under the nose, nothing red over the mouth or teeth, chin drips removed or left as a faint grey-brown trail. The slap handprints stay, a little paler.
2. **The choke (scene 4).** 大山's purple face is regraded to a flushed red-brown, the camera no longer pushes in on his rolled eyes, and the extreme close-up of the eyes is replaced by his hands going slack on the sleeve.
3. **Captions and cards.** Three caption lines, two cards and one end-card entry use milder wording. The audio is unchanged.

## Rebuild

One command per scene, from anywhere:

```
bash ep03/bili/scripts/build_scene.sh 1     # links to the full cut (nothing to soften)
bash ep03/bili/scripts/build_scene.sh 2     # links to the full cut (nothing to soften)
bash ep03/bili/scripts/build_scene.sh 3
bash ep03/bili/scripts/build_scene.sh 4
bash ep03/bili/scripts/build_scene.sh 5
bash ep03/bili/scripts/join.sh              # only when all five are final -> ep03-bili.mp4, ep03-bili.clean.mp4
```

Each build writes `sceneN.bili.mp4` (captions) and `sceneN.bili.clean.mp4`, and a log in `qc/build_sceneN.log`. It waits for the shared render lock (`ep02/.render.lock`) and releases it when the picture is rendered.

Rerun a scene's build whenever that scene is re-rendered or one of its drawings is replaced upstream. The build always starts from the scene's current drawings, scripts, subs and audio.

## How it works

`build_scene.sh N` runs four steps through `scripts/build.py`:

- **prep**: rebuilds `gen/sceneN/` as a mirror of `ep03/sceneN/gen/`. Drawings listed in `scripts/soft_config.py` (`SOFT`, keyed by filename) are written as softened copies, and so are the mouth patches that sit on them (`PATCH_BASE`). Everything else is a symlink, so the mirror costs a few megabytes.
- **subs**: copies the scene's own `sceneN.subs.json` to `subs/` with the lines in `CAPTION_SWAPS` replaced. A swap is keyed by the Chinese line; if the line is no longer in the scene the build stops and says so.
- **render**: loads the scene's own `render.py` with its drawing folder pointed at the mirror, the card text in `RENDER_SWAPS` replaced, and the scene's entry in `HOOKS` applied (scene 4's choke changes). A card swap must match the scene's source exactly once, or the build stops.
- **captions**: the scene's own `captions.py` on the result, with the scene's own audio.

`scripts/soften.py` does the recolouring. Inside the shapes listed for a drawing it touches only pixels that are actually red, and it never repaints black line art, so lips, teeth and jaw keep their lines. Three treatments: `dry` (brown trace), `clean` (red removed, filled from the skin around it), `pale` (handprints, part of the way back to skin). Small faces and bared teeth use `mode: tint`, which recolours each pixel in place and fills nothing in. Shapes stay off 大山's maroon tracksuit; an edge guard refuses any large red area that runs out of a shape.

## When a drawing changes upstream

- Same face position: nothing to do, rerun the build.
- Face moved, or a new drawing with blood: add or re-measure its entry in `SOFT`. `prep` prints a `CHECK` line for drawings a scene uses that look as if they have red on skin and have no entry (a rough flag; a maroon sleeve next to a hand sets it off too).
- Look at the result before trusting it:

```
PY=<the project's python>
$PY ep03/bili/scripts/qc_pairs.py out.jpg scene4/cand/rnc_G      # before | after for matching entries
$PY ep03/bili/scripts/qc_pairs.py ep03/bili/qc/blood_before_after.jpg   # every entry
$PY ep03/bili/scripts/build.py render 4 /tmp/x --preview 26.2,35.5      # single frames of the soft cut, no lock needed
```

## Files

- `scripts/soft_config.py`: everything that is softened or swapped, in one place.
- `scripts/soften.py`, `build.py`, `build_scene.sh`, `join.sh`, `qc_pairs.py`, `try.py`.
- `gen/sceneN/`: softened drawings plus symlinks (rebuilt by every run).
- `subs/sceneN.subs.json`: soft-cut caption files.
- `qc/blood_before_after.jpg`: before and after of every softened drawing. `qc/build_sceneN.log`: build logs.
