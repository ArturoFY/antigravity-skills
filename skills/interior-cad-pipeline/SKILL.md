---
name: interior-cad-pipeline
description: >-
  Orchestrates end-to-end interior design projects across PDF floorplan
  analysis, 3D modeling or continuing/redesigning existing models in SketchUp
  2025 (via interior-cad-mcp su_* tools), consistent photorealistic AI
  post-rendering (Antigravity built-in Nano Banana image generator or MCP
  render_* tools), BOQ quantity takeoffs (CSV), toggleable SketchUp 3D
  dimensions (05_ARQ_COTAS), and detailed flat 2D (Z=0) DWG plans, interior
  elevations, A3/A2 title blocks, and PDF sheets in AutoCAD 2024 (acad_* tools).
  Use when designing interior spaces, turning a PDF floorplan into 3D + renders
  + CAD plans/elevations/BOQ, or continuing/redesigning an existing SketchUp
  project.
---

# Interior Design CAD, BOQ & Render Pipeline (v0.3.0)

Execute complete interior design deliverables — from a new brief/PDF floorplan
OR an already-started SketchUp `.skp` model — through **SketchUp 2025 3D ->
Consistent Photorealistic Renders -> Detailed Flat 2D `.dwg` Plans, Elevations,
A3/A2 Sheets & PDFs in AutoCAD 2024 -> Automatic BOQ Quantity Takeoff (CSV)**.

## Non-Negotiable Rules

1. **Always work in METERS (`m`)**: Every coordinate, wall length, furniture
   dimension, and camera height is strictly in meters. Verify dimensions against
   [Interior Ergonomics & CAD Standards](./references/interior-ergonomics-and-cad-standards.md).
2. **Always back up before editing/redesigning an existing `.skp`**: Call
   `su_save_model(backup_copy=True)` before any destructive edit or redesign.
3. **Reuse and grow the local SKP library**: Check `su_list_skp_library` first;
   whenever you model a reusable custom furniture piece (sofa, TV console,
   armchair, table, lamp, bed, cabinet), save it via
   `su_save_entity_to_library(entity_name, category)`.
4. **Keep SketchUp 3D dimensions toggleable & clean**: Put any visual SketchUp
   dimensions exclusively on tag **`05_ARQ_COTAS`** via `su_add_dimension_3d`.
   Always call `su_toggle_dimensions(visible=False)` *before* capturing viewport
   screenshots for rendering so dimensions never pollute photorealistic renders.
5. **Render cleanly without hitting free-tier `429` errors**:
   - **Default**: Use Antigravity's built-in Nano Banana image generator
     (`generate_image` with the SketchUp viewport PNG passed in `ImagePaths` and
     a strict geometry-lock prompt). For Day -> Night consistency, pass the
     approved Day render PNG + SketchUp PNG as `ImagePaths` so every plant leaf,
     wood grain, curtain fold, and decor item stays 100% identical.
   - **Optional MCP API**: Use `render_perspective_gemini` /
     `render_relight_existing` / `render_style_variations` only when the user
     explicitly asks to use their billed Google AI Studio `GEMINI_API_KEY`.
6. **Always deliver ONE unified studio-grade `.dwg` (`Model` + `Layout`) — never scatter views into separate files**:
   - Use **`acad_build_master_project_dwg`** as the default CAD tool. It
     outputs ONE single `.dwg` following the studio monochrome/grayscale
     architectural graphic standard:
     * **SOLID BLACK poché** (`A-MUROS-POCHE`) on cut walls & floor/ceiling
       slabs; **soft light gray** (`A-MOBILIARIO`) on loose furniture; dark
       medium weight on custom carpentry; **45° architectural oblique ticks**
       (`_ARCHTICK`) with **2-tier exterior dimension chains** (partial +
       total) on all 4 sides of Plan and both sides of Sections; minimalist
       **open-triangle section cut markers** (`A/A'`, `B/B'`).
     * **Paper Space Layout (`A-01_LAMINA`, ISO A3/A2 in mm)**: Top full-width
       framed **Planta** + Bottom side-by-side framed **Cortes / Elevación**,
       right-aligned underlined titles (`ESC 1/50`), and optional Peruvian
       horizontal **Membrete** (`include_title_block=True/False` with
       `owner`, `address`, `designer`, `drafter`, `sheet_code`,
       `floor_finish_note`), plotted cleanly to PDF from the Layout tab.
   - Only use standalone `acad_build_2d_plan_from_sketchup` /
     `acad_build_2d_elevation_from_sketchup` if the user explicitly asks for an
     isolated standalone view.

## Choose the Right Entry Mode

### Mode A — New Project or Floorplan PDF
1. Extract clear dimensions, wall thickness, ceiling height, and openings from
   the PDF/brief; confirm any ambiguous dimensions first.
2. Build envelope (`su_create_room_shell` / `su_create_wall` + `su_cut_opening`),
   furnish via `su_place_skp_component` or detailed grouped modeling, and save
   reusable pieces with `su_save_entity_to_library`.

### Mode B — Continue / Partial Edit on an Existing `.skp`
1. Run `su_save_model(backup_copy=True)` first.
2. Call `su_inspect_model_deep` and `su_get_selection` (if the user selected
   specific objects or a room in SketchUp, scope edits to that selection).
3. Use `su_transform_entity` (move/rotate/scale), `su_apply_material`,
   `su_set_tag_visibility`, and targeted additions without disturbing untouched
   areas.

### Mode C — Full Redesign on an Existing `.skp`
1. Run `su_save_model(backup_copy=True)` and `su_inspect_model_deep`.
2. Call `su_clear_non_structural` (keeps `01_ARQ_MUROS`, `01_ARQ_PISO`,
   `01_ARQ_TECHO`, `01_ARQ_VANOS` by default — or pass `preserve_names` for
   custom untagged walls in legacy models).
3. Rebuild the interior layout, save new reusable furniture to the SKP library,
   capture updated perspectives, render, and export updated CAD + BOQ.

## Standard Delivery Sequence (Phases 3–6)

### Phase 3: Cameras, Visual Verification & Optional 3D Dimensions
- Ensure `su_toggle_dimensions(visible=False)` before capturing viewports.
- Create 2 interior perspectives (`eye z = 1.45–1.55 m`, `fov_deg = 56–62`,
  `two_point_perspective = True`) and capture both via `su_capture_viewport`.
- Inspect every PNG visually; fix collisions, floating items, or framing before
  rendering. Optionally add toggleable 3D dimensions on `05_ARQ_COTAS` for
  client inspection in SketchUp.

### Phase 4: Consistent Photorealistic Renders
- Render the hero perspective with strict geometry lock (built-in Nano Banana
  `generate_image` by default; `render_*` if billed API requested).
- Chain the Night/alternate lighting render from the approved Day render PNG so
  all furniture, foliage, and decor stay 100% consistent.

### Phase 5: Single Studio Master `.dwg` (`Model` + `Layout`) & PDF (AutoCAD 2024)
- Call **`acad_build_master_project_dwg`** passing `project_name`,
  `dwg_filename`, `sections` (default: horizontal `A-A'` + vertical `B-B'`),
  `elevations` (optional focal walls), `paper_size="A3"`, `preferred_scale=50`,
  `floor_finish_note`, `include_title_block` (`True` with `owner`/`address`/
  `designer`/`drafter`/`sheet_code`, or `False` for pure minimalist sheets),
  `open_in_autocad=True`, and `export_pdf=True`.
- Confirm AutoCAD 2024 opens the single master `.dwg` with `Model` (SOLID black
  cut walls + 2-tier ARCHTICK dims + open-triangle cuts) and `A-01_LAMINA`
  Layout (Top Planta / Bottom Cortes + optional Membrete) plus the plotted PDF.

### Phase 6: Automatic Quantity Takeoff / Metrado (BOQ)
- Call `su_compute_takeoff_boq` to compute floor/ceiling m², gross vs. net wall
  paint m² (deducting doors & windows), net baseboard ml, openings schedule,
  and full furniture inventory, exported directly to an Excel-ready `.csv`.

## Verification Checklist
Before presenting a finished interior project, verify:
- [ ] Ergonomic clearances (`>= 0.80 m` main walkways, `>= 0.60 m` secondary)
      are respected in 3D.
- [ ] Reusable furniture pieces were saved to `SKP_LIBRARY_DIR` via
      `su_save_entity_to_library`.
- [ ] Tag `05_ARQ_COTAS` was hidden during viewport captures for rendering.
- [ ] Day/Night renders are anchor-chained for 100% object & decor continuity.
- [ ] AutoCAD 2D plan/elevation is strictly flat (`Z=0`), uses `ARCH_METROS`
      (2 exact decimals), has proportional labels, and saved cleanly as `.dwg`
      (+ optional `.pdf`).
- [ ] BOQ takeoff CSV (`OUTPUT_DIR/metrados/*.csv`) was generated and summarized.
