"""
Buduje arkusz BOM z JEDNĄ kolumną obrazów ('Set') z folderu eksportu Stage 1
(fusion_bom_capture.py: bom_data.json + thumbs/). Wariant fusion_bom_to_xlsx.py
bez kolumny 'Detail'.

Uzycie:
    py -3.14 skrypty/bom_xlsx_set_only.py <folder_eksportu> <plik_wyjsciowy.xlsx>

Wymaga: openpyxl, Pillow (uzyj zwyklego CPythona, nie 3.14t).
"""
import sys, os, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image as XLImage
from openpyxl.utils import get_column_letter
from PIL import Image as PILImage

ROW_PT = 72
IMG_PX = 88
HEADER_FILL = "FF1F3A5F"; PART_FILL = "FFF4F7FB"; FAST_FILL = "FFFDF6EC"; TOTAL_FILL = "FFE8EDF3"
THIN = Side(style="thin", color="FFD0D0D0"); BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

# (key, header, width, align) -- 'image' (set) handled specially
COLS = [
    ("idx", "#", 5, "center"),
    ("image", "Set", 14, "center"),
    ("part_number", "Part Number", 16, "left"),
    ("name", "Component", 40, "left"),
    ("type", "Type", 10, "center"),
    ("qty", "Qty", 7, "center"),
    ("material", "Material", 18, "left"),
    ("mass_g", "Unit Mass (g)", 13, "right"),
    ("volume_cm3", "Volume (cm3)", 13, "right"),
    ("dims", "Dimensions L x W x H (mm)", 26, "right"),
    ("body_count", "Bodies", 8, "center"),
]


def fit(src, dst):
    im = PILImage.open(src); im.thumbnail((IMG_PX, IMG_PX)); im.save(dst); return dst


def main():
    export_dir, out_path = sys.argv[1], sys.argv[2]
    meta = json.load(open(os.path.join(export_dir, "bom_data.json"), encoding="utf-8"))
    items = meta["items"]
    ordered = [it for it in items if it["type"] == "Part"] + [it for it in items if it["type"] == "Fastener"]
    thumb_dir = os.path.join(export_dir, "thumbs")
    tmp_dir = os.path.join(export_dir, "_resized_set"); os.makedirs(tmp_dir, exist_ok=True)

    wb = Workbook(); ws = wb.active; ws.title = "BOM"
    ncol = len(COLS); last = get_column_letter(ncol)
    ws.merge_cells("A1:%s1" % last)
    c = ws["A1"]; c.value = "Bill of Materials  -  %s" % meta.get("design", "")
    c.font = Font(name="Arial", size=14, bold=True, color="FF1F3A5F"); ws.row_dimensions[1].height = 26
    ws.merge_cells("A2:%s2" % last)
    c = ws["A2"]; c.value = "Generated %s   |   %d rows   |   single image (Set)" % (meta.get("generated", ""), len(ordered))
    c.font = Font(name="Arial", size=9, italic=True, color="FF666666"); ws.row_dimensions[2].height = 16

    hrow = 4
    for ci, (k, h, w, a) in enumerate(COLS, 1):
        cell = ws.cell(row=hrow, column=ci, value=h)
        cell.font = Font(name="Arial", size=10, bold=True, color="FFFFFFFF")
        cell.fill = PatternFill("solid", start_color=HEADER_FILL)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
        ws.column_dimensions[get_column_letter(ci)].width = w
    ws.row_dimensions[hrow].height = 30

    r = hrow + 1
    for n, it in enumerate(ordered, 1):
        fill = PART_FILL if it["type"] == "Part" else FAST_FILL
        ws.row_dimensions[r].height = ROW_PT
        dims = it.get("dim_mm", [])
        dims_txt = " x ".join(str(d) for d in dims) if dims else ""
        for ci, (k, h, w, a) in enumerate(COLS, 1):
            if k == "image":
                val = None
            elif k == "idx":
                val = n
            elif k == "dims":
                val = dims_txt
            else:
                val = it.get(k, "")
                if val == 0 and k in ("mass_g", "volume_cm3"):
                    val = ""
            cell = ws.cell(row=r, column=ci, value=val)
            cell.fill = PatternFill("solid", start_color=fill); cell.border = BORDER
            cell.font = Font(name="Arial", size=10)
            cell.alignment = Alignment(horizontal=a, vertical="center", wrap_text=(a == "left"))
            if k == "mass_g" and isinstance(val, (int, float)): cell.number_format = "#,##0.0"
            if k == "volume_cm3" and isinstance(val, (int, float)): cell.number_format = "#,##0.00"
        # embed set image only
        img_name = it.get("image") or ""
        img_col = next(i for i, (kk, *_) in enumerate(COLS, 1) if kk == "image")
        p = os.path.join(thumb_dir, img_name) if img_name else ""
        if p and os.path.isfile(p):
            try:
                ws.add_image(XLImage(fit(p, os.path.join(tmp_dir, img_name))), "%s%d" % (get_column_letter(img_col), r))
            except Exception:
                ws.cell(row=r, column=img_col, value="(image error)")
        else:
            ws.cell(row=r, column=img_col, value="(no image)")
        r += 1

    last_row = r - 1
    name_col = next(i for i, (k, *_) in enumerate(COLS, 1) if k == "name")
    qty_col = next(i for i, (k, *_) in enumerate(COLS, 1) if k == "qty")
    ws.cell(row=r, column=name_col, value="TOTAL PIECES").font = Font(name="Arial", size=10, bold=True)
    ql = get_column_letter(qty_col)
    tc = ws.cell(row=r, column=qty_col, value="=SUM(%s%d:%s%d)" % (ql, hrow + 1, ql, last_row))
    tc.font = Font(name="Arial", size=10, bold=True); tc.alignment = Alignment(horizontal="center")
    for ci in range(1, ncol + 1):
        cell = ws.cell(row=r, column=ci); cell.fill = PatternFill("solid", start_color=TOTAL_FILL); cell.border = BORDER

    ws.freeze_panes = "A%d" % (hrow + 1)
    ws.auto_filter.ref = "A%d:%s%d" % (hrow, last, last_row)
    wb.save(out_path)
    print("Wrote %s  (rows: %d, single Set image column)" % (out_path, len(ordered)))


if __name__ == "__main__":
    main()
