# Interior Ergonomics, SketchUp Tags & AutoCAD 2D Standards

All dimensions are in **meters (`m`)** unless noted otherwise.

## 1. Standard Architectural & Ergonomic Dimensions

| Element | Standard Range (m) | Notes |
| :--- | :--- | :--- |
| Floor-to-ceiling height | `2.50 – 2.70` | Default `2.60 m` in residential apartments |
| Interior / exterior wall thickness | `0.10 – 0.15` / `0.15 – 0.25` | Default `0.15 m` |
| Interior door (clear opening) | `0.80 – 0.90` W × `2.10` H | Bathroom door `0.70 – 0.75 m` |
| Main entry door | `0.90 – 1.00` W × `2.10 – 2.20` H | `sill_height_m = 0.0` |
| Standard window | `1.20 – 2.40` W × `1.20 – 1.40` H | `sill_height_m = 0.90 – 1.00` |
| Kitchen base cabinet / countertop | Depth `0.60`, Height `0.90` | Backsplash clearance `0.55 – 0.60 m` |
| Kitchen upper cabinet | Depth `0.35`, Bottom Z `1.50`, Height `0.70 – 0.90` | Leave `>= 1.00 – 1.20 m` aisle before island |
| Dining table & chair clearance | Table H `0.75`, W `0.90 – 1.00` | Allow `0.80 – 0.90 m` behind chairs |
| Living room sofa (3-seater) | `2.10 – 2.40` W × `0.90 – 0.95` D × `0.80` H | Coffee table `0.40 – 0.45 m` from sofa edge |
| TV viewing center height | Center Z `1.05 – 1.15` | Console depth `0.40 – 0.45 m`, H `0.45 – 0.55 m` |
| Queen / King bed | `1.60 × 2.00` / `2.00 × 2.00`, H `0.55` | Nightstand `0.50 × 0.45 × 0.55`; side walkway `>= 0.65 m` |
| Closet / Wardrobe | Depth `0.60`, Height `2.40 – 2.60` | Sliding door clearance `0.80 m`; hinged `0.90 m` |
| Work desk | Depth `0.60 – 0.70`, Height `0.75` | Chair clearance `>= 0.90 m` |

## 2. Standard SketchUp 2025 Tag Hierarchy

- `01_ARQ_MUROS` — Perimeter and partition walls
- `01_ARQ_PISO` — Floor slab / flooring finish
- `01_ARQ_TECHO` — Ceiling slab / drywall soffit (hide for plan DXF export)
- `01_ARQ_VANOS` — Doors, frames, windows, glass
- `02_INT_MOBILIARIO` — Loose furniture (sofas, tables, beds, chairs)
- `02_INT_CARPINTERIA` — Built-in millwork (kitchen, closets, TV wall)
- `03_INT_ILUMINACION` — Pendants, recessed spots, LED strips
- `04_INT_DECORACION` — Rugs, plants, curtains, artwork

## 3. Standard AutoCAD 2024 Layer Palette

| Layer | ACI Color | Lineweight | Usage |
| :--- | :-: | :-: | :--- |
| `A-MUROS` | `7` (White) | `0.35 mm` | Cut walls |
| `A-MUROS-BAJOS` | `8` (Gray) | `0.25 mm` | Half walls / partitions |
| `A-PUERTAS-VENTANAS` | `4` (Cyan) | `0.18 mm` | Doors, swings, windows |
| `A-MOBILIARIO` | `3` (Green) | `0.15 mm` | Furniture plan |
| `A-CARPINTERIA` | `30` (Orange) | `0.18 mm` | Custom cabinetry / millwork details |
| `A-ILUMINACION` | `2` (Yellow) | `0.13 mm` | Ceiling fixtures & switches |
| `A-COTAS` | `1` (Red) | `0.13 mm` | Overall & partial dimensions |
| `A-TEXTO` | `7` (White) | `0.15 mm` | Room labels & callouts |
| `A-HATCH` | `253` (Light Gray) | `0.09 mm` | Floor/wall hatches |
| `A-DETALLES` | `5` (Blue) | `0.20 mm` | Section & detail callout marks |

## 4. Camera & Render Prompt Checklist

- **Interior perspective camera**: Eye at `z = 1.50 m`, Target at `z = 1.35 – 1.50 m`,
  `fov_deg = 58`, `two_point_perspective = True`. Avoid placing the camera
  inside a wall; keep `>= 0.25 m` off the wall face.
- **High-signal Gemini render prompt ingredients**:
  1. Flooring material & plank/tile direction (e.g., *porcelanato gris mate 60×120 cm* or *madera roble europeo natural*).
  2. Wall finish (*yeso blanco cálido mate*, *panel acanalado nogal*).
  3. Lighting recipe (*luz natural difusa por cortina velo blanco + tira LED cálida 3000K en foseado*).
  4. Hero material textures (*lino bouclé beige*, *cuarzo Calacatta*, *herrajes negro mate*).
