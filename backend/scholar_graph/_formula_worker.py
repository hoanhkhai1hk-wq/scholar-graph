"""Local image-to-LaTeX inference; no paper material is sent to a provider."""
import contextlib
import json
from pathlib import Path
import sys


def native_subscripts(textpage, bounds):
    """Read small lowered glyphs, in PDF coordinates. Never infer absent letters."""
    import ctypes
    from pypdfium2 import raw
    left, bottom, right, top = bounds
    glyphs = []
    for i in range(textpage.count_chars()):
        x, y = ctypes.c_double(), ctypes.c_double()
        if not raw.FPDFText_GetCharOrigin(textpage, i, x, y):
            continue
        if not (left <= x.value <= right and bottom <= y.value <= top):
            continue
        char = textpage.get_text_range(i, 1)
        if char.strip():
            glyphs.append((char, x.value, y.value, raw.FPDFText_GetFontSize(textpage, i),
                           textpage.get_charbox(i)[2]))
    if not glyphs or len(glyphs) > 500:
        return []
    size = max(g[3] for g in glyphs)
    found = []
    for base, x, y, font, end in glyphs:
        if font < .92 * size or not base.isalnum():
            continue
        lowered = sorted((g for g in glyphs if .52*font <= g[3] <= .85*font
                          and .1*font <= y-g[2] <= .45*font and g[1] >= end-.22*font),
                         key=lambda g: g[1])
        run = ''
        for char, pos, baseline, small, edge in lowered:
            if pos-end > .28*font or not (char.isascii() and char.isalnum()):
                break
            if run and abs(previous-baseline) > .06*font:
                break
            run += char
            previous, end = baseline, edge
        if run and len(run) <= 16:
            found.append({'base': base, 'value': run})
    return found


def recognize(source, manifest, model_dir):
    import numpy as np
    import pypdfium2 as pdfium
    from paddleocr import FormulaRecognition
    model = FormulaRecognition(model_name='PP-FormulaNet-S', model_dir=model_dir,
                               device='cpu', cpu_threads=4, enable_mkldnn=False)
    regions = json.loads(Path(manifest).read_text(encoding='utf-8'))
    document = pdfium.PdfDocument(source)
    results = []
    try:
        for region in regions:
            page = document[region['page_number']-1]
            crop = None
            try:
                x0,y0,x1,y1 = region['bbox']
                textpage = page.get_textpage()
                try:
                    width, height = page.get_size()
                    bounds = (
                        max(0,(x0-.025)*width), max(0,(1-y1-.005)*height),
                        min(width,(x1+.025)*width), min(height,(1-y0+.005)*height))
                    source_text = textpage.get_text_bounded(*bounds)
                    subscripts = native_subscripts(textpage, bounds)
                finally:
                    textpage.close()
                passes = []
                # Fixed views for every formula, with no access to test answers.
                # Two matching views and native glyph checks are required downstream.
                for name, scale, horizontal, vertical in [
                        ('expanded', 2.5, .025, .005),
                        ('tight', 3.0, .012, .004),
                        ('review', 3.5, .018, .006)]:
                    view_bitmap = page.render(scale=scale)
                    view_image = view_bitmap.to_pil().convert('RGB')
                    try:
                        crop = view_image.crop((
                            max(0,round((x0-horizontal)*view_image.width)),
                            max(0,round((y0-vertical)*view_image.height)),
                            min(view_image.width,round((x1+horizontal)*view_image.width)),
                            min(view_image.height,round((y1+vertical)*view_image.height))))
                        values = list(model.predict(np.asarray(crop)[:,:,::-1].copy(), batch_size=1))
                        if len(values) != 1:
                            raise ValueError('Invalid formula result count')
                        passes.append({'view':name, 'scale':scale,
                                       'latex':str(values[0]['rec_formula'])})
                    finally:
                        if crop is not None:
                            crop.close()
                            crop = None
                        view_image.close()
                        view_bitmap.close()
                results.append({'region_id':region['region_id'], 'latex':passes[0]['latex'],
                                'passes':passes, 'native_source_text':source_text,
                                'native_subscripts':subscripts})
            finally:
                if crop is not None: crop.close()
                page.close()
    finally:
        document.close()
    return results


if __name__ == '__main__':
    try:
        with contextlib.redirect_stdout(sys.stderr):
            value = recognize(*sys.argv[1:])
        sys.stdout.write(json.dumps(value, ensure_ascii=False, allow_nan=False))
    except Exception:
        sys.stdout.write('{"error":"local_formula_recognition_failed"}')
        raise SystemExit(1)
