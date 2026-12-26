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

# Interior Design CAD, BOQ, Melamine, Render & Client 3D Portal Pipeline (v1.1.0)

Execute complete interior design deliverables — from an external `.dxf`/vector
`.pdf` floorplan, a new brief, OR an already-started SketchUp `.skp` model —
through **Bidirectional CAD->3D Ingestion -> SketchUp 2025 3D Modeling Pro
(Follow-Me, Booleans/Niches, Interior Group Editing, SectionPlanes, Collision
Audit, LayOut Vector HLR) -> Consistent Photorealistic Renders -> Multi-Sheet
Single-DWG (`A-01`, `A-02` Cielo Raso, `A-03` Carpintería, `S-01` Seguridad
INDECI) + Visual QA & PDFs in AutoCAD 2024 -> BOQ Quantity Takeoff, Preliminary
Budget (PEN S/ / USD $) & 18 mm Melamine Cutlist Optimizer (`2.44 x 1.83 m`) ->
1-Click Self-Hosted Client 3D Showcase Portal (`.glb` Three.js + Day/Night
Slider + PDFs + PIN + Admin Panel)**.

## Non-Negotiable Rules

1. **Always work in METERS (`m`)**: Every coordinate, wall length, furniture
   dimension, and camera height is strictly in meters. Verify dimensions against
   [Interior Ergonomics & CAD Standards](./references/interior-ergonomics-and-cad-standards.md).
2. **Multi-instance SketchUp support**: Call `su_ping(discover_all=True)` if
   multiple SketchUp 2025 windows are open, and `su_ping(switch_port=9877)` to
   target a specific window.
3. **Use vector CAD ingestion for external `.dxf` or `.pdf` floorplans**:
   Run `cad_parse_external_plan` (pass `roi_normalized=[0, 0, 1, 0.56]` on
   multi-view sheets) or `su_build_3d_from_external_plan` to lift exact walls
   into SketchUp 2025.
4. **Always back up before editing/redesigning an existing `.skp`**: Call
   `su_save_model(backup_copy=True)` before destructive edits. For partial
   edits inside existing furniture groups, prefer `su_edit_group_interior`
   (`list_children`, `add_shelf`, `add_vertical_divider`, `resize_bounds`,
   `recolor_child`) instead of deleting & rebuilding.
5. **Model architectural details cleanly in 3D**:
   - Use `su_create_profile_extrusion` (Follow-Me presets: `zocalo`, `cornisa`,
     `foseado_led`, `encimera`, `liston`, or custom `profile_2d_m`).
   - Use `su_solid_boolean_or_niche` (`recessed_niche`, `union`, `subtract`,
     `intersect`) for illuminated wall niches and clean cabinetry solids.
   - Always run `su_audit_ergonomics_collisions(min_walkway_m=0.80)` before
     rendering or exporting CAD to catch overlaps, tight passages, or floating
     furniture!
6. **Reuse and grow the local SKP library**: Check `su_list_skp_library` first;
   save reusable furniture pieces via `su_save_entity_to_library`.
7. **Keep SketchUp 3D dimensions toggleable & clean**: Put 3D dimensions on
   `05_ARQ_COTAS` via `su_dimensions_3d(action="add", ...)`, and always call
   `su_dimensions_3d(action="hide")` *before* capturing viewports for renders.
8. **Render cleanly without hitting free-tier `429` errors**:
   - **Default**: Use Antigravity's built-in Nano Banana image generator
     (`generate_image` with SketchUp viewport PNG in `ImagePaths`). Chain Day ->
     Night from the approved Day PNG + SketchUp PNG for 100% continuity.
   - **Optional MCP API**: Use `render_interior_gemini(mode="perspective"|"relight"|"variations")`
     only when the user asks to use a billed Google AI Studio `GEMINI_API_KEY`.
9. **Always deliver ONE unified multi-sheet studio `.dwg` (`Model` + `Layouts`) AND visually QA every tab**:
   - Use **`acad_build_master_project_dwg`** with `use_clean_2d_blocks=True`,
     `run_visual_qa=True`, optional `template_dxf_path` / `CAD_TEMPLATE_PATH`,
     and optional `extra_sheets=["ceiling", "carpentry", "safety"]`:
     * `A-01_LAMINA`: Planta Amoblada + Cortes `A-A'` / `B-B'`.
     * `A-02_CIELO_RASO`: Reflected Ceiling Plan + LED cove + Cortes `C-C'`/`D-D'`.
     * `A-03_CARPINTERIA`: Interior elevations + Paper Space `CUADRO DE VANOS`.
     * `S-01_SEGURIDAD`: INDECI Safety & Evacuation plan + Legend.
   - For curved/complex HLR vector sheets directly from SketchUp 2025 Pro, call
     `su_export_cad(format="layout_vector"|"layout_hybrid")`.
   - Always inspect every generated `visual_qa` PNG preview (`PASS`) before
     presenting deliverables.

## Choose the Right Entry Mode

### Mode A — External Floorplan (`.dxf` / Vector `.pdf`) or New Brief
1. Run `cad_parse_external_plan` -> `su_build_3d_from_external_plan` (or build
   with `su_create_room_shell` / `su_create_wall` + `su_cut_opening`).
2. Add architectural details (`su_create_profile_extrusion`,
   `su_solid_boolean_or_niche`), furnish via `su_place_skp_component` or
   grouped modeling, and save reusable items with `su_save_entity_to_library`.

### Mode B — Continue / Partial Edit on an Existing `.skp`
1. Run `su_save_model(backup_copy=True)`, `su_inspect_model_deep`, and
   `su_get_selection`.
2. Edit non-destructively via `su_edit_group_interior`, `su_transform_entity`,
   `su_apply_material`, and `su_manage_tag`.

### Mode C — Full Redesign on an Existing `.skp`
1. Run `su_save_model(backup_copy=True)` and `su_inspect_model_deep`.
2. Call `su_clear_non_structural` and rebuild the interior layout cleanly.

## Standard Delivery Sequence (Phases 3–6)

### Phase 3: Ergonomics Audit, Cameras & Visual Verification
- Run `su_audit_ergonomics_collisions(min_walkway_m=0.80)` and fix any `FAIL`
  collisions or floating items.
- Call `su_dimensions_3d(action="hide")`, create 2 interior perspectives
  (`eye z = 1.45–1.55 m`, `fov_deg = 56–62`, `two_point_perspective = True`),
  and visually inspect `su_capture_viewport` PNGs.

### Phase 4: Consistent Photorealistic Renders
- Render hero perspective with strict geometry lock (built-in Nano Banana
  `generate_image` by default; `render_interior_gemini` if billed API requested).
- Chain Night/alternate lighting from the approved Day render PNG.

### Phase 5: Multi-Sheet Studio Master `.dwg`, Visual QA & PDFs (AutoCAD 2024)
- Call **`acad_build_master_project_dwg`** with `extra_sheets` matching the
  project (`["ceiling", "carpentry"]` residential; `["ceiling", "carpentry", "safety"]`
  commercial), `use_clean_2d_blocks=True`, `run_visual_qa=True`,
  `open_in_autocad=True`, `export_pdf=True`.
- Verify every generated `visual_qa` PNG preview passes cleanly (`PASS`).

### Phase 6: BOQ Metrado, Preliminary Budget (PEN/USD) & Melamine 18 mm Cutlist
- Call `su_compute_takeoff_boq(include_budget=True, currency="PEN")` for room
  metrados + preliminary budget CSV (using editable `precios_unitarios.json`).
- When custom melamine furniture is designed, call
  `cad_melamine_cutlist_and_budget(from_active_sketchup=True)` (or pass exact
  `furniture_specs`) to produce the Placacentro/Sodimac cutlist CSV, `2.44 x 1.83 m`
  sheet optimization, tapacanto ml, visual PNG cutting diagram, and combined
  preliminary budget!

### Phase 7 (Optional): Publish Interactive 3D Client Showcase to VPS (`v1.1.0`)
- When the user asks to share the project online or generate a client link,
  call **`cad_publish_client_portal`** with `project_slug`, `title`,
  `client_name`, `render_paths` (Day & Night PNGs for the interactive slider),
  `plan_pdf_paths` (plotted `A-01`/`A-02`/`A-03`/`S-01` PDFs), optional
  `access_pin`, and `show_budget=False` (default hidden; toggleable anytime in
  `/admin`). It exports a lightweight `.glb` 3D model + SketchUp cameras and
  uploads everything to the VPS, returning the ready-to-share client URL!

## Verification Checklist
Before presenting a finished interior project, verify:
- [ ] `su_audit_ergonomics_collisions` passed with zero 3D collisions.
- [ ] Reusable furniture pieces were saved via `su_save_entity_to_library`.
- [ ] Tag `05_ARQ_COTAS` was hidden (`su_dimensions_3d(action="hide")`) before renders.
- [ ] Day/Night renders are anchor-chained for 100% object & decor continuity.
- [ ] Master `.dwg` passed `visual_qa` (`PASS`) across all Layout tabs.
- [ ] BOQ CSV, Preliminary Budget CSV, and Melamine Cutlist CSV + PNG diagram
      (when applicable) were generated and summarized.
- [ ] If published to the VPS portal, share the client URL, PIN (if set), and
      remind the user they can toggle budget visibility & branding in `/admin`.
