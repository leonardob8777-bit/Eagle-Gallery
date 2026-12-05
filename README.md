# Eagle Gallery

## Card themes

`catalogs/card-v1.json` lists the Wallet card themes shown in Eagle's Card screen.
Each image lives in `card/themes/<id>.png` and must be exactly 1200x757 (Wallet's
1.586 ratio). Adding or changing a theme here does not require a new Eagle IPA.

Each entry in `themes` has `id`, `names` (en, es, zh-Hans, ru, vi), `category`,
`categoryNames`, `image` (an absolute raw.githubusercontent.com URL under
`card/themes/`), `sha256`, `byteCount` (at most 4 MiB), `width`, `height` and
`source` (where the artwork came from). Eagle checks size, SHA-256 and pixel size
before it shows or applies a theme. Likes use the `card` kind of the eagle-likes Worker.

Run `python3 scripts/verify_card_catalog.py` before publishing.

## Passcode and Wallpapers catalogs

`catalogs/passcode-v1.json` and `catalogs/wallpaper-v1.json` are the publisher-owned
catalogs for Eagle's Passcode and Wallpapers screens. The Passcode catalog has
nine installable digit designs with animated in-app previews. The Wallpapers
catalog has nine matching static backgrounds rendered from the same HTML
concepts with imitation keypad controls hidden. Updating these JSON files and
assets later does not require a new Eagle IPA.

Each passcode entry in `themes` has:

```json
{
  "id": "example-passcode",
  "name": "Example",
  "description": "Ten lock-screen digits",
  "authors": "Eagle",
  "version": "1",
  "preview": "https://raw.githubusercontent.com/leonardob8777-bit/Eagle-Gallery/main/previews/passcode/example-passcode.png",
  "url": "https://raw.githubusercontent.com/leonardob8777-bit/Eagle-Gallery/main/passcode/packages/example-passcode.passthm",
  "byteCount": 123456,
  "sha256": "64 lowercase hexadecimal characters"
}
```

The owner-supplied `EaglePasscodeThemes.zip` contains nine animated full-screen
HTML concepts, not `.passthm` digit images. `scripts/prepare_passcode_packages.py`
recreates their key shapes and palettes as ten static PNG digits per package.
Each catalog entry now has a downloadable `.passthm` and a separate animated
in-app preview (`demoURL`, `demoByteCount`, `demoSha256`). The package changes
the real Passcode digits through Eagle's existing Apply action; it does not
animate the system keypad. The source archive SHA-256 is
`98a752d5c3210cb7eda8f36f89392e19708f1d5a949e7036282386dc7332b6db`.
`scripts/prepare_passcode_demos.py` inlines the supplied runtime and disables
external font requests for the animated previews. The catalog's static preview
depicts the actual installable digit set.

Each wallpaper entry in `wallpapers` uses the same `id`, `name`, `description`,
`authors`, `preview`, `url`, `byteCount`, and `sha256` fields, with a `.tendies`
ZIP package and optional `minimumIOSMajor` (default 17). The example above is
documentation only; neither catalog advertises an example theme. Keep IDs
stable for favorites and use a new package URL for every content revision.

The matching wallpaper packages are separate from the Passcode digit packages.
They install through Eagle's existing PosterBoard importer and must then be
selected in Wallpapers. The rendered backgrounds are static; CSS animation
remains in Eagle's in-app preview.

Passcode packages retain Eagle's existing `.passthm` import and digit apply
flow. Wallpaper packages retain its `.tendies` import into PosterBoard, followed
by selection in Apple's Wallpapers app. The client checks the advertised package
size and SHA-256 before importing. Publish previews and packages first, verify
their public URLs and hashes, then commit and publish the catalog change.

Run `python3 scripts/verify_personal_catalogs.py --packages-dir passcode/packages --wallpaper-packages-dir wallpapers/packages`
before publishing a batch. Upload and verify every package before publishing
its catalog entry.

Remote artwork catalog for Eagle. Packages contain the original PNG frames and
are published without image recompression. The app verifies package size,
SHA-256, frame count, and exact dimensions before caching or applying a theme.

## September expansion (2026-09-08)

- Dock: 62 new backgrounds (41 Live and 21 Static), for 490 remote styles total.
- Island: 208 additions selected from the full Dock collection, including the
  new backgrounds. The selection favors patterns, flowing light, textures and
  compositions that remain clear at Island size. Small text, poorly fitting
  portraits and weak perimeter detail were excluded after visual review.
- Island additions contain 109 animations and 99 fixed artworks, for 250 remote
  styles total. Eagle 1.0.4 only loads remote Island content in its Live section;
  both types appear there. Fixed artworks repeat an identical frame and do not
  animate. The app's bundled Static section is unchanged.
- This is a server-only content update: no new IPA, app code, native geometry,
  previously published themes, or existing packages are changed.

Dock packages are hosted in `v8`. New Island packages use the existing
`island-gifs-v1` release required by Eagle 1.0.4's URL validation. Island keeps
the exact Vortex alpha mask on a 1200 × 500 canvas, 17 frames at 6 FPS, archive
SHA-256 and 17 per-frame hashes. Packages download on demand, not with the app.

`metadata/september-2026.json` records the additions, source hashes, Island crop
anchors and a review decision for all 490 Dock candidates. Detailed build
manifests and local source-path inventories remain outside this repository.

Preparation and publication are separate commands:

1. `prepare_september_expansion.py` inventories sources, prepares Dock, renders
   candidate contact sheets, selects Island artwork and builds the packages.
2. `verify_september_expansion.py` checks every frame and source, renders small
   previews, and runs the actual Eagle Swift catalog validators on the candidates.
3. `publish_september_expansion.py` uploads without replacing existing assets
   and verifies every public asset's server-side SHA-256 and byte count.
4. `stage_september_expansion.py` installs the candidates only after offline
   and public-asset checks. Catalogs and previews are then committed together.

## TwiGal batch (2026-09-05)

`scripts/prepare_twigal_batch.py SOURCE OUTPUT` prepares 68 videos and one static
image without changing their originals or the application's Dock geometry.
It writes a candidate catalog, packages, previews, source hashes, and review
contact sheets to a new output directory. It does not publish automatically.

- Application frames: 1146 × 318 RGB PNG, aspect-fill with a centered crop.
- Videos: 17 frames at 6 FPS, matching the existing app contract. Long clips use
  the opening 17-frame sequence; short clips repeat at their source speed.
- Static image: one frame at 1 FPS.
- No baked corner mask, colored padding, or resizing of the native Dock.
- Animated gallery previews: 573 × 159 looping GIFs, as in the existing gallery.
- Packages must pass frame/dimension checks and remain below the app's 30 MiB
  limit. Their compressed size and SHA-256 are recorded in the catalog.

Release assets must be uploaded and made public before publishing the candidate
catalog and previews. Existing catalog entries are preserved unchanged.

## Static / Live batch (2026-09-05)

`scripts/prepare_mixed_batch.py SOURCE OUTPUT` prepares the `fotosvideos`
collection: 39 static images, 37 animated GIFs, and 2 videos. This brings the
catalog to 182 styles (46 Static and 136 Live). The v6 packages use the same
dimensions, frame rate, and native-mask contract as the existing collection.
Selected vertical crops keep faces visible without adding padding or changing
the Dock shape. GIF previews preserve timing when identical frames are merged.
The output manifest records source hashes and crop anchors for reproducibility.
Media remains remotely hosted; none of this batch is embedded in the IPA.

## Island Live pilot

`scripts/prepare_island_live.py VIDEO VORTEX_PNG OUTPUT` creates the first
Island-only animation, Singularity. Each of its 17 frames has the exact
1200 × 500 canvas and byte-identical alpha channel of the existing Vortex
asset. Only the RGB artwork inside that mask changes; native geometry is not
part of this package. The video is sampled at the established 6 FPS rate.

`catalogs/island-live-v1.json` describes the independent `island-v1` release,
including archive and per-frame SHA-256 hashes. This pilot does not modify the
Dock catalog or its packages. The app verifies all frames before applying,
uses one still frame under Reduce Motion, and retains the existing Island
replacement/removal transaction. Real-device visual acceptance is a separate
step from build and package validation.

## More collection (2026-09-05)

`scripts/prepare_more_batch.py SOURCE OUTPUT` prepares the mixed `more`
collection without changing its originals. The v7 release adds 186 Static and
60 Live styles, bringing Dock Gallery to 428 styles. Every generated frame is
an RGB PNG at 1146 × 318 with a full-bleed aspect-fill crop; Live styles retain
the established 17-frame, 6 FPS contract. Packages remain online and download
only when selected, so the new artwork is not embedded in Eagle's IPA.
