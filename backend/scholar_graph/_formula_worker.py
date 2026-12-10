"""Local image-to-LaTeX inference; no paper material is sent to a provider."""
import contextlib
import json
from pathlib import Path
import sys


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
            bitmap = page.render(scale=2.5)
            image = bitmap.to_pil().convert('RGB')
            crop = None
            try:
                x0,y0,x1,y1 = region['bbox']
                textpage = page.get_textpage()
                try:
                    width, height = page.get_size()
                    source_text = textpage.get_text_bounded(
                        max(0,(x0-.025)*width), max(0,(1-y1-.005)*height),
                        min(width,(x1+.025)*width), min(height,(1-y0+.005)*height))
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
                                'passes':passes, 'native_source_text':source_text})
            finally:
                if crop is not None: crop.close()
                image.close(); bitmap.close(); page.close()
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
