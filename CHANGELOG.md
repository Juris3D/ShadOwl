# Changelog

## v2.1 (2026-12-14): saving fixed

- **PNG saving was broken in v2:** the file was never written, though the screen said "PNG saved" (a variable left
  behind by the camera refactor made the naming step fail after the message). Fixed.
- **PNG and REC now open a "Save as…" dialog** that remembers its folder (separately for pictures and videos).
  Browsers without it fall back to a normal download.
- The on-screen message reports what really happened: the saved file name, "sent to downloads", "cancelled" or the error.

## v2 (2026-12-14): free camera, ShadOwl name

- **Free orbit camera** for 3D shaders: drag = orbit, right-drag / Shift-drag = pan, wheel = zoom.
  The viewer finds the shader's camera-ray line and inserts a hook (statement form, plain assignment, global
  declarations and inline `render(eye, normalize(…))` calls are all recognised). 318 glsl-studies shaders get it.
- **Default view** always one key away: V, double-click, or the ⌂ button. At default the hook is off and
  the shader runs exactly as written (pixel-identical). Changing shader or camera preset also starts at default.
- Pivot and up axis found by a 3-pixel probe render; up axis can be set by hand (auto / ±X / ±Y / ±Z).
- Shaders that use the mouse themselves (iMouse) keep it; **G** / 🎥 Orbit hands the mouse to the camera.
- If the hooked version doesn't compile, the original runs with a fixed camera.
- Renamed from "Thunder Shader Viewer" to **ShadOwl**; first GitHub release.

## v1 (2026-12-14): Thunder Shader Viewer

- One offline HTML page, WebGL2.
- Dialects: glsl-studies, Shadertoy (`mainImage`), GLSL ES 1.00 / glslsandbox, desktop `#version 330`.
- Controls built from uniforms; comment-driven dropdown labels and slider ranges.
- Folder library with collection groups, preview pictures, filter, module greying and twin redirect.
- Live reload, source editor with line-true errors, PNG and WebM capture, texture channels.
- GPU-friendly frame throttling and automatic resolution.
