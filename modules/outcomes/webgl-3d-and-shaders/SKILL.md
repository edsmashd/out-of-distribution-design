---
name: design-webgl-3d-and-shaders
description: "Build photoreal or stylized interactive Three.js/WebGL 3D scenes, physically coherent PBR materials (metal, wood, cloth, paper, water), liquid-glass refraction, and pointer-driven lighting within strict frame and context budgets. Not for non-tech local business sites."
---

# WebGL, Three.js 3D Craft & Shaders

## When to invoke
Use when a **Tech, Software, Gaming, Hardware, or Experience** brief calls for an interactive 3D hero object, walkable Three.js environment, procedural architecture/landscape, physically based materials, liquid-glass UI refraction, or pointer-driven WebGL relighting/particles.

## When NOT to invoke
Do NOT invoke on local places (cafes, bakeries, clinics), ordinary B2B forms/dashboards (`Operate`), or physical-product pages that belong in real photography unless the brief explicitly asks for an interactive 3D product render.

## 1. Physical Realism & Material Discipline (PBR, Never Plastic)
Every material must obey real optical physics so 3D objects read as tangible matter rather than default shiny Three.js primitives:
- **Color space & tone mapping:** render in linear working space with **ACES Filmic** or **AgX** tone mapping and calibrated exposure; supply an HDR environment map (`PMREMGenerator` / IBL) so reflections carry real world light.
- **Conductors (Metals: steel, brass, gold, copper, iron):** `metalness: 0.9–1.0`, colored specular (`F0` from real metal tint), subtle directional brushed anisotropy and micro-roughness variation (`0.15–0.45`)—never mirror-clean perfection.
- **Dielectrics & Organics:**
  - **Wood:** procedural growth rings + cathedral grain + open pore roughness/bump variation + warm directional key light.
  - **Woven Cloth / Paper:** thread-level normal map + `sheen` (`MeshPhysicalMaterial`) + fiber roughness variation; paper reads matte (`roughness 0.8–0.95`) with subtle warm/cool fiber tint.
  - **Water & Liquid Glass:** Fresnel reflections, depth-aware absorption/tint, Gerstner/normal-wave detail, refractive edge lip (`transmission`, `ior ~1.45–1.52`, subtle chromatic dispersion at curved rims—never muddy grey blur).
- **Geometry & silhouette craft:** bevel every hard edge so specular highlights catch the rim; ground every object with contact shadows or ambient occlusion (`GTAO`/baked contact plane) so nothing floats.

## 2. Lighting, Camera & Pointer Restraint
- **Studio 3-point baseline:** one large soft key (`45°`), half-strength fill opposite, crisp rim behind to separate silhouette from ground; studio product camera at `50–85mm` equivalent focal length (`FOV ~28°–40°`) to avoid cheap wide-angle distortion.
- **Damped pointer interaction:** never snap camera/object rotation directly to `mousemove`. Interpolate one damped pointer target inside the rAF loop (`lerp` or spring physics) with tight angular clamps so the hero stays composed and returns gracefully on pointer leave.
- **2D relighting & depth maps:** when adding pointer-driven lighting to a 2D illustration/portrait, drive normal/depth-map shading with restrained specular falloff and disable on `(hover: none)` touch devices.

## 3. Frame Budget, Retina & Lifecycle Guardrails
1. **Retina clarity without GPU melt:** clamp `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))` and resize cleanly via `ResizeObserver` (`clientWidth`/`clientHeight`, never unscaled `getBoundingClientRect`).
2. **Context cap:** maximum **`4` live WebGL contexts** per page (prefer **`1`** shared canvas/renderer with scissor views for multi-object grids). Exceeding browser WebGL context limits silently blanks earlier canvases.
3. **Zero leaks:** dispose geometries, materials, textures, and render targets on unmount; cancel `requestAnimationFrame` cleanly; pause rendering when offscreen (`IntersectionObserver`) or tab hidden (`document.visibilityState`).
4. **Degradation & motion safety:**
   - Always render a clean static fallback (high-res poster render or styled CSS surface) when WebGL is unavailable or context is lost (`webglcontextlost`).
   - Under `prefers-reduced-motion: reduce`, hold the hero pose still (disable idle orbits, particle drift, and auto-turntables) while keeping manual inspection accessible.

## 4. Visual Verification (Same Model, Better Language)
- For multi-part procedural scenes, define numeric dimensions/attachment coords first (`parts.json` or typed layout constants), render preview angles (front, 3/4, mobile `390px`), verify `0` floating gaps, `0` z-fighting, `0` black/inverted normals, and check `p99` frame stability + zero WebGL console warnings before shipping.
