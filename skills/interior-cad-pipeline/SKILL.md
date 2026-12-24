---
name: interior-cad-pipeline
description: >-
  Orchestrates end-to-end interior design projects across PDF floorplan
  analysis, 3D modeling in SketchUp 2025 (via interior-cad-mcp su_* tools),
  photorealistic AI post-rendering via Google Gemini Image API (render_* tools),
  and 2D construction/detail plans in AutoCAD 2024 (acad_* tools). Enforces
  real-world metric ergonomics, tag/layer hygiene, visual viewport verification
  before rendering, and geometry-locked render prompts. Use when designing
  interior spaces, turning a PDF floorplan into 3D + renders + CAD plans, or
  operating SketchUp/AutoCAD MCP tools.
---

# Interior Design CAD & Render Pipeline

Execute complete interior design workflows seamlessly from a client brief or
floorplan PDF to **SketchUp 2025 3D -> Google Gemini Photorealistic Renders ->
AutoCAD 2024 2D Plans & Details**.

## Non-Negotiable Rules

1. **Always work in METERS (`m`)**: Every coordinate, wall length, furniture
   dimension, and camera height is strictly in meters. Verify dimensions against
   [Interior Ergonomics & CAD Standards](./references/interior-ergonomics-and-cad-standards.md)
   so doors, counters, and clearances never look out of scale.
2. **Confirm ambiguous PDF dimensions before modeling**: When starting from a
   floorplan PDF, extract room clear width/depth, ceiling height, wall
   thickness, and door/window locations first. State any inferred dimensions
   clearly before executing geometry mutations.
3. **Never render blind**: Always call `su_capture_viewport` and inspect the
   resulting PNG to verify proportions, camera framing, wall cuts, and zero
   overlapping furniture *before* invoking `render_perspective_gemini`.
4. **Clean tags & atomic steps**: Put every SketchUp entity on its standard tag
   (`01_ARQ_MUROS`, `01_ARQ_PISO`, `01_ARQ_TECHO`, `02_INT_MOBILIARIO`,
   `03_INT_ILUMINACION`, `04_INT_DECORACION`) so ceilings can be hidden cleanly
   for top-down plan exports (`su_export_2d_dxf`).
5. **Lock geometry in AI post-renders**: Keep `preserve_geometry=True` on
   `render_perspective_gemini` so the rendered output matches the exact
   AutoCAD/SketchUp dimensions built for the client.

## End-to-End 5-Phase Workflow

### Phase 1: Brief & PDF Floorplan Extraction
1. If the user provides a PDF/image floorplan, read every legible dimension,
   door swing, window sill/width, column/beam, and plumbing/electrical constraint.
2. Confirm with the user (or apply standard defaults noted explicitly):
   - Room clear dimensions (`width x depth x height`, default height `2.60 m`,
     wall thickness `0.15 m`).
   - Functional program (required furniture, storage, lighting zones).
   - Design style & material palette (e.g., *Japandi cálido*, *Moderno
     minimalista*, *Industrial elegante*).

### Phase 2: 3D Architecture & Furnishing in SketchUp 2025
1. Verify connectivity with `su_ping` and check available real furniture models
   via `su_list_skp_library`.
2. Build the envelope: `su_create_room_shell` (or custom `su_create_wall` for
   irregular/L-shaped plans) + `su_cut_opening` for doors (`sill_height_m=0.0`,
   `height_m=2.10`) and windows (`sill_height_m=0.90–1.00`, `height_m=1.20–1.40`).
3. Populate furniture & custom cabinetry:
   - Prefer real `.skp` models via `su_place_skp_component` when present in
     `SKP_LIBRARY_DIR`.
   - Use `su_create_box_furniture` for custom millwork (kitchen counters,
     closets, TV panels, islands) or placeholder volumes when no `.skp` exists.
4. Apply base colors/textures (`su_apply_material`) so material boundaries
   (wood, stone, plaster, fabric, matte black metal) are visually distinct for
   the AI renderer.

### Phase 3: Cameras & Visual Verification
1. Create at least 2 interior perspective scenes with `su_create_scene_camera`:
   - Human eye level `z = 1.45–1.55 m`, `fov_deg = 55–62`,
     `two_point_perspective = True` (keeps vertical walls straight).
2. Create 1 orthographic top-down plan scene (`perspective = False`,
   `hide_tags = ["01_ARQ_TECHO"]`) for AutoCAD export.
3. Capture each perspective via `su_capture_viewport` and inspect visually; fix
   any collisions, floating items, or awkward crops with `su_undo` / edits.

### Phase 4: Photorealistic Post-Render (Google Gemini Image API)
1. Call `render_perspective_gemini` (or `render_style_variations` for day/night
   or material comparisons) passing the verified SketchUp PNG + optional
   moodboard/texture references.
2. Specify concrete finishes, lighting temperature (`2700K–3000K` warm indirect
   LED vs. `4000K` task light), flooring direction, curtains, and natural
   ambient styling without altering geometry.

### Phase 5: 2D Plans & Construction Details in AutoCAD 2024
1. Export orthographic views from SketchUp via `su_export_2d_dxf`.
2. Run `acad_setup_interior_layers` to standardize `A-MUROS`, `A-MOBILIARIO`,
   `A-CARPINTERIA`, `A-ILUMINACION`, `A-COTAS`, `A-TEXTO`, and `A-DETALLES`.
3. Add room labels, key dimensions (`acad_add_plan_elements_dxf`), and open the
   result directly in AutoCAD 2024 (`acad_open_dxf_live`) for final sheet
   layout / plotting.

## Verification Checklist
Before presenting a finished interior project, verify:
- [ ] Minimum ergonomic circulation paths (`>= 0.80–0.90 m` main walkways,
      `>= 0.60 m` secondary clearance) are respected in the 3D layout.
- [ ] Every SketchUp perspective was captured and checked before AI rendering.
- [ ] Renders preserve exact room proportions and openings from SketchUp.
- [ ] 2D DXF has standard layers (`A-MUROS`, `A-MOBILIARIO`, `A-COTAS`,
      `A-TEXTO`) in meters and opens cleanly in AutoCAD 2024.
