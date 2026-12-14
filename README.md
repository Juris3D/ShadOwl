# ShadOwl

**A Thunder shader viewer**: one offline HTML page that opens, plays and lets you explore GLSL fragment shaders,
with a free orbit camera for 3D ones.

Made for browsing [gokayfem/glsl-studies](https://github.com/gokayfem/glsl-studies) (1000+ procedural studies),
but it reads Shadertoy code, glslsandbox / Book of Shaders files and desktop `#version 330` shaders too.
It opens with a built-in demo: glsl-studies' vacuum fluorescent display (VFD).

**Run it:** open [`index.html`](index.html) in a Chromium browser (Chrome, Edge, Vivaldi, Brave). Nothing to install,
no server. Or use it online: **https://juris3d.github.io/ShadOwl/** (once GitHub Pages is switched on for this repo).

## Using it with glsl-studies

1. `git clone https://github.com/gokayfem/glsl-studies`
2. In ShadOwl: **Folder…** and pick that folder. Every study appears on the left, grouped by collection, with its
   preview picture. Next time, the **↺ glsl-studies** button reopens it with one click.
3. Click a study, or step through them with **PgUp / PgDn**. Type in the filter box to search (`vfd`, `electronics/09`).

Greyed, italic entries are function modules (libraries with no `main()`); clicking one opens its playable edition
in `animated/`.

## Features

- **Reads many dialects:** glsl-studies (`uTime`, `uLightMode`, `uCamMode`, `uOpen`…), Shadertoy (`mainImage`, even
  bare pasted snippets), GLSL ES 1.00 / glslsandbox (`time`, `resolution`, `gl_FragColor`), and `#version 330`.
- **Controls build themselves** from each shader's uniforms. A comment such as
  `uniform int uView; // 0 = Hero, 1 = Close, 2 = Reverse` becomes a named dropdown; `// 0..3` sets a slider range;
  colour uniforms get a colour picker. Values carry over between shaders, so you can compare studies under the same light.
- **Free camera** for 3D shaders: drag = orbit, right-drag / Shift-drag = pan, wheel = zoom.
  **V**, double-click or **⌂ Default view** goes back to the shader's own framing.
- **Live reload:** edit a file in your own editor; the picture updates on save. A built-in source panel (**E**)
  compiles with **Ctrl+Enter**; compile errors show real line numbers and jump to the line.
- **3-second loops** for glsl-studies (their design), free-running time for everything else.
- **PNG** snapshot (**S**), **WebM** recording (exactly one loop when looping), each with a "Save as…" dialog that
  remembers its folder (a plain download in browsers without one).
- **Texture channels:** unbound `sampler2D` inputs get a noise texture; load your own image per channel.
- **Stays responsive on heavy shaders:** never queues more than one frame on the GPU, and lowers the render
  resolution automatically when slower than ~22 fps.

## On phones and tablets

The online version works on phones: the panels slide in from the sides (☰ library, ⚙ controls), one finger orbits,
two fingers pinch-zoom and pan, double-tap gives the default view. Folder browsing needs a desktop Chromium browser;
on a phone, open single shader files with **Files…** or just enjoy the built-in demo.

## Keys

| Key | Action |
| --- | --- |
| Drag / right-drag / wheel | orbit / pan / zoom the camera |
| V, double-click | default view |
| G | camera mouse on / off (for shaders that use the mouse themselves) |
| Space | play / pause |
| ← → | step 1/60 s (paused) |
| R | time to 0 |
| PgUp / PgDn, [ ] | previous / next shader |
| L / C | cycle light mode / camera preset |
| O | animate `uOpen` 0 ↔ 1 |
| S | save PNG |
| E | source editor |
| F | fullscreen |
| H | hide the side panels |

## How the free camera works

Most 3D shaders build their camera ray in one recognisable line, like
`vec3 rd = normalize(f*2.35 + x*uv.x + y*uv.y);`. ShadOwl finds that line and inserts a hook right after it, which
turns the ray origin and direction around a pivot:

```
o' = P + T + R·((o − P)·zoom)        d' = R·d
```

To place the pivot and pick the world's "up", it first renders three pixels of the default view with the hook in
probe mode, reading back where the camera is and which way the screen points. The centre ray's closest approach to
the world origin becomes the pivot (scenes are built around it). The up axis is the world axis nearest to
*screen-up − 0.6·forward*, which gets both Y-up scenes and Z-up "table top" scenes right. It can be set by hand in
the Camera panel.

At the default view the hook is switched off, so the shader runs exactly as written (verified pixel-identical).
If the hooked version fails to compile, ShadOwl silently runs the original with a fixed camera.

Of the ~1000 runnable glsl-studies shaders, 318 get the free camera. Most of the rest are 2D studies, which have no camera to move.

**A shader scene is a film set.** It's built to look right from its hero angle; swing far off and you'll see where
it ends (unlit backsides, a floor that just stops, lights painted for one direction).

## Limits

- One pass only: Shadertoy shaders with Buffer A/B… passes aren't supported. (glsl-studies doesn't need them.)
- Live reload needs a Chromium browser (File System Access API). Firefox can open files and folders, but won't see
  later edits.
- WebGL2 required.

## Repository

| Path | What |
| --- | --- |
| `index.html` | the viewer, built: one self-contained file |
| `src/shadowl.template.html` | the source |
| `src/demo/` | the built-in demo shader |
| `tools/build.py` | `python3 tools/build.py` writes `index.html` (embeds the demo) |
| `history/` | every released version, as it was |

## Credits

By **Thunder Owl** ([Juris3D](https://github.com/Juris3D)), built with Claude.
The built-in VFD demo and the uniform conventions come from
[glsl-studies](https://github.com/gokayfem/glsl-studies) by Gökay Aydoğan (MIT). See
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

MIT license: see [LICENSE](LICENSE).
