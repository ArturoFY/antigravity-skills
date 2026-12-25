---
name: interior-cad-pipeline
description: >-
  Orchestrates end-to-end interior design projects across PDF floorplan
  analysis, 3D modeling or continuing/redesigning existing models in SketchUp
  2025 (via interior-cad-mcp su_* tools), consistent photorealistic AI
  post-rendering via Google Gemini Image API (render_* tools), and clean flat
  2D (Z=0) DWG plans in AutoCAD 2024 (acad_* tools). Enforces real-world metric
  ergonomics, SKP library reuse/auto-saving, visual viewport verification
  before rendering, anchor-chained day/night consistency, and clean exterior
  ARCH_METROS dimensioning. Use when designing interior spaces, turning a PDF
  floorplan into 3D + renders + DWG plans, or continuing/redesigning an
  existing SketchUp project.
---

# Interior Design CAD & Render Pipeline (v0.2.0)

Execute complete interior design workflows seamlessly — from a new brief/PDF
floorplan OR an already-started SketchUp `.skp` model — through **SketchUp 2025
3D -> Consistent Google Gemini Renders -> Clean Flat 2D `.dwg` Plans in AutoCAD
2024**.

## Non-Negotiable Rules

1. **Always work in METERS (`m`)**: Every coordinate, wall length, furniture
   dimension, and camera height is strictly in meters. Verify dimensions against
   [Interior Ergonomics & CAD Standards](./references/interior-ergonomics-and-cad-standards.md).
2. **Always back up before editing/redesigning an existing `.skp`**: Call
   `su_save_model(backup_copy=True)` before any destructive edit or redesign.
3. **Reuse and grow the local SKP library**: Check `su_list_skp_library` first;
   whenever you model a reusable custom furniture piece (sofa, TV console,
   armchair, table, lamp, bed, cabinet), save it to the library via
   `su_save_entity_to_library(entity_name, category)` so future projects can
   place it immediately.
4. **Never render blind, and lock Day/Night consistency**: Always inspect
   `su_capture_viewport` PNGs before rendering. When producing Day/Night or
   lighting variations, keep `lock_to_first_render=True` on
   `render_style_variations` (or use `render_relight_existing`) so plant
   foliage, wood grain, decor, and curtains stay 100% identical across lighting
   variants.
5. **Always export clean flat 2D (`Z=0`) plans to AutoCAD 2024**: Never rely on
   raw 3D SketchUp DXF export for 2D architectural plans (it carries 3D tilt,
   meshes, and oversized text). Always use `acad_build_2d_plan_from_sketchup`
   (which extracts flat 2D walls/openings/furniture, applies metric
   `ARCH_METROS` 2-decimal exterior dimensions, inserts directly into the open
   AutoCAD `.dwg`, and saves natively as `.dwg`).

## Choose the Right Entry Mode

### Mode A — New Project or Floorplan PDF
1. Extract clear dimensions, wall thickness, ceiling height, and openings from
   the PDF/brief; confirm any ambiguous dimensions first.
2. Build envelope (`su_create_room_shell` / `su_create_wall` + `su_cut_opening`),
   furnish via `su_place_skp_component` or grouped custom modeling, and save
   reusable pieces with `su_save_entity_to_library`.

### Mode B — Continue / Partial Edit on an Existing `.skp`
1. Run `su_save_model(backup_copy=True)` first.
2. Call `su_inspect_model_deep` and `su_get_selection` (if the user selected
   specific objects or a room in SketchUp, scope edits to that selection).
3. Use `su_transform_entity` (move/rotate/scale), `su_apply_material`,
   `su_set_tag_visibility`, and targeted additions without disturbing untouched
   areas of the user's model.

### Mode C — Full Redesign on an Existing `.skp`
1. Run `su_save_model(backup_copy=True)` and `su_inspect_model_deep`.
2. Call `su_clear_non_structural` (keeps `01_ARQ_MUROS`, `01_ARQ_PISO`,
   `01_ARQ_TECHO`, `01_ARQ_VANOS` by default — or confirm with the user if
   untagged walls should be preserved via `preserve_names`).
3. Rebuild the interior layout, save reusable new furniture to the SKP library,
   capture updated perspectives, render, and update the 2D `.dwg` plan.

## Standard Delivery Sequence (Phases 3–5)

### Phase 3: Cameras & Visual Verification
- Create 2 interior perspectives (`eye z = 1.45–1.55 m`, `fov_deg = 56–62`,
  `two_point_perspective = True`) and capture both via `su_capture_viewport`.
- Visually inspect the PNGs; fix collisions, floating furniture, or framing
  before rendering.

### Phase 4: Consistent Photorealistic Renders (Google Gemini)
- Render the hero perspective with `render_style_variations(...,
  lock_to_first_render=True)` so Variant 1 establishes the room and Variants
  2..N relight the exact same room (e.g., Day -> Warm Night 3000K LEDs).
- For follow-up lighting tweaks on an already-approved render, call
  `render_relight_existing`.

### Phase 5: Clean Flat 2D Plan & Native `.dwg` in AutoCAD 2024
- Call `acad_build_2d_plan_from_sketchup` with `insert_into_active_dwg=True`
  and `save_dwg_filename="<proyecto>_planta.dwg"`.
- Verify that the plan is strictly flat 2D (`Z=0`, Top 2D Wireframe view),
  dimensions show 2 decimals (`4.00`, `3.50`) cleanly outside the walls, and
  furniture labels stay proportional inside each piece.

## Verification Checklist
Before presenting a finished interior project, verify:
- [ ] Ergonomic clearances (`>= 0.80 m` main walkways, `>= 0.60 m` secondary)
      are respected in the 3D layout.
- [ ] Newly created reusable furniture pieces were saved to `SKP_LIBRARY_DIR`
      via `su_save_entity_to_library`.
- [ ] Day/Night renders used anchor-chained consistency (`lock_to_first_render=True`
      or `render_relight_existing`) with matching furniture/decor.
- [ ] AutoCAD 2D plan is flat (`Z=0`), uses `ARCH_METROS` (2 decimals), has
      zero overlapping text, was inserted into the active drawing, and saved as
      `.dwg`.
