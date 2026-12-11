"""Documentation-only evidence preparation and PDF verification; no service writes."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
COMMITS = ['cc774b5', 'a39c2c8', '146af6f6', 'bfb882bd', '0db94a00']
FAST = [
    'data/baseline-cc774b5-20261209/container-fast.xml',
    'test-records/reference-abstract-fix-20261210/prepush-fast-223.xml',
    'test-records/library-reader-refinement-20261211/publish-fast-223.xml',
    'test-records/evidence-notes-export-20261211/publish-fast-223.xml',
    'test-records/research-groups-matrix-20261211/publish-fast-223.xml',
]
FEATURES = [
    '六大模块既有实现、统一原文段落坐标、贡献加权RRF、显示与搜索焦点修复',
    '参考文献兜底、公式校验拦截、标题与摘要修复；P1-3只有评估',
    '论文库与阅读器布局交互精修',
    '证据笔记与Markdown/BibTeX/RIS导出',
    '研究分组与四列可回源文献比较矩阵',
]


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def junit(raw, expected=223):
    root = ET.fromstring(raw)
    cases = root.findall('.//testcase')
    assert len(cases) == expected, (len(cases), expected)
    assert not any(root.findall('.//' + tag) for tag in ['failure', 'error', 'skipped'])
    return {'passed': expected, 'failures': 0, 'errors': 0, 'skipped': 0,
            'sha256': hashlib.sha256(raw).hexdigest()}


def expected_claims():
    # Preserve the 19 unchanged historical measurements, replacing only M16.
    spec = importlib.util.spec_from_file_location('historical_metrics', ROOT / 'scripts/sync_submission_metrics.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    claims = module.collect()
    audit = read(ROOT / 'test-records/item04-recovery-20261209/recovery-audit.json')
    assert audit['before_obtained'] == 32 and audit['after_obtained'] == 40
    assert audit['newly_downloaded_and_parsed_this_recovery'] == 8
    assert audit['final_batch']['status'] == 'completed'
    assert audit['final_batch']['succeeded_count'] == 40 and audit['final_batch']['failed_count'] == 0
    assert len(audit['references']) == 40
    assert {x['number'] for x in audit['references']} == set(range(1, 41))
    assert all(x['pdf_hash_verified'] and x['pdf_bytes'] > 0 and x['chunk_count'] > 0 for x in audit['references'])
    row = next(x for x in claims if x['id'] == 'M16')
    row.update(label='参考文献获取（本机官方样本）', display='40条中40取得 / 0未取得',
               source='test-records/item04-recovery-20261209/recovery-audit.json',
               report='test-records/item04-recovery-20261209/README.md',
               derivation='after_obtained=40；final_batch completed、成功40/失败0；40份pdf_hash_verified且有解析分块；累计验收a39c2c8，原实现135e024；仅本机隔离库')
    return claims


def prepare():
    cloud = read(HERE / 'cloud-version-check.json')
    assert cloud['status'] == 200 and cloud['url'].endswith('/api/workspace/system')
    versions, evidence = [], []
    previous = None
    for short, file, feature in zip(COMMITS, FAST, FEATURES):
        full = git('rev-parse', short).decode().strip()
        if previous:
            subprocess.run(['git', 'merge-base', '--is-ancestor', previous, full], cwd=ROOT, check=True)
        previous = full
        if file.startswith('data/'):
            raw = (ROOT / file).read_bytes()
            availability = '本机历史文件；未随公开仓库分发'
        else:
            raw = git('show', full + ':' + file)
            assert raw.replace(b'\r\n', b'\n') == (ROOT / file).read_bytes().replace(b'\r\n', b'\n')
            availability = '已在对应提交内核验'
        result = junit(raw)
        evidence.append({'commit': full, 'file': file, 'availability': availability, **result})
        versions.append({'short_commit': short, 'commit': full, 'code_implemented': feature,
                         'local_verified': {'fast_regression': '223/223', 'evidence': file},
                         'cloud_verified': '未验证'})
    subprocess.run(['git', 'merge-base', '--is-ancestor', '135e024', 'a39c2c8'], cwd=ROOT, check=True)
    for directory, count in [
        ('library-reader-refinement-20261211/browser-sticky-review', 13),
        ('evidence-notes-export-20261211/browser-final', 12),
        ('research-groups-matrix-20261211/browser-layout-final', 10),
    ]:
        file = 'test-records/' + directory + '/acceptance.json'
        data = read(ROOT / file)
        assert len(data['results']) == count and all(x['passed'] for x in data['results'])
        evidence.append({'file': file, 'browser_passed': count,
                         'model_calls_performed': data['modelCallsPerformed']})
    write(HERE / 'version-evidence.json', {'versions': evidence, 'cloud_functions_verified': False})
    write(ROOT / 'docs/version-capabilities.json', {
        'material_version': '2026-12-11-task-A', 'source_revision': versions[-1]['commit'],
        'scope': '文档与版本登记；未改业务代码、协议标识或部署', 'versions': versions,
        'cloud_observation': {'observed_at': cloud['requested_at'], 'endpoint': cloud['url'],
                              'http_status': cloud['status'], 'self_reported': cloud['response'],
                              'functional_verification': '未验证', 'deployment_performed': False},
        'ranking': {'verified_hybrid_method': '贡献加权RRF', 'bge_reranker_large': '仅本机Top-N评估，未上线',
                    'cloud_reranker_verified': '未验证'},
    })
    write(ROOT / 'docs/submission-metrics.json', {
        'date': '2026-12-11', 'scope': 'M16按真实40/40恢复审计更新，其余19项保持各自历史批次；本机不等于云端。',
        'claims': expected_claims(),
    })
    print('Prepared five-version register and source-backed 20-metric registry.')


def verify(build_dir):
    from pypdf import PdfReader
    import pypdfium2 as pdfium
    from PIL import Image, ImageDraw
    claims = expected_claims()
    assert read(ROOT / 'docs/submission-metrics.json')['claims'] == claims
    md = (ROOT / 'docs/technical-document.md').read_text(encoding='utf-8')
    pdf = ROOT / 'docs/technical-document.pdf'
    reader = PdfReader(pdf)
    assert 1 <= len(reader.pages) <= 30
    compact = ''.join(''.join(p.extract_text() or '' for p in reader.pages).split())
    for row in claims:
        assert row['display'] in md, row['id']
        assert ''.join(row['display'].split()) in compact, row['id']
    for phrase in ['a39c2c8', '223/223', '40/40', '贡献加权', 'RRF', 'reranker未上线',
                   'Top-N', '2917.219', '16.6468', 'cc774b5', '未验证', '黄伟浩', '广州商学院']:
        assert phrase in compact, ('PDF missing phrase', phrase)
    for file in ['README.md', 'docs/technical-document.md']:
        content = (ROOT / file).read_text(encoding='utf-8')
        assert 'a39c2c8' in content and '223/223' in content and '40/40' in content
        assert '40条中32取得 / 8未取得' not in content
    versions = read(ROOT / 'docs/version-capabilities.json')
    table = (ROOT / 'docs/version-capabilities.md').read_text(encoding='utf-8')
    assert len(versions['versions']) == 5
    assert all(v['cloud_verified'] == '未验证' and v['commit'] in table for v in versions['versions'])
    assert "prefix='/api/v2'" in (ROOT / 'backend/scholar_graph/workspace_routes.py').read_text(encoding='utf-8')
    assert "@router.get('/system')" in (ROOT / 'backend/scholar_graph/workspace_routes.py').read_text(encoding='utf-8')
    assert '/api/v2/' in (ROOT / 'frontend/app/api/workspace/[...path]/route.ts').read_text(encoding='utf-8')
    current = junit((HERE / 'fast-223.xml').read_bytes())
    original = ET.parse(ROOT / FAST[-1]).getroot()
    final = ET.parse(HERE / 'fast-223.xml').getroot()
    identities = lambda root: [(x.get('classname'), x.get('name')) for x in root.findall('.//testcase')]
    assert identities(original) == identities(final)
    out = build_dir / 'technical-pages'
    out.mkdir(parents=True, exist_ok=True)
    pages = []
    renders = pdfium.PdfDocument(str(pdf))
    for i, page in enumerate(renders):
        page.render(scale=1.25).to_pil().save(out / f'page-{i+1:02}.png')
        text = page.get_textpage()
        for n in range(text.count_chars()):
            x0, y0, x1, y1 = text.get_charbox(n)
            if x1 > x0 and y1 > y0:
                assert x0 >= 0 and y0 >= 0 and x1 <= page.get_width()+1 and y1 <= page.get_height()+1, (i+1, n)
        pages.append({'page': i+1, 'chars': text.count_chars(), 'out_of_page_characters': 0})
    sheet = Image.new('RGB', (1080, ((len(pages)+2)//3)*535), '#dce5e1')
    draw = ImageDraw.Draw(sheet)
    for i in range(len(pages)):
        picture = Image.open(out / f'page-{i+1:02}.png').convert('RGB')
        picture.thumbnail((350, 510)); x, y = (i%3)*360+5, (i//3)*535+22
        sheet.paste(picture, (x, y)); draw.text((x, y-18), str(i+1), fill='black')
    sheet.save(HERE / 'technical-contact-sheet.png')
    report = {'passed': True, 'metric_checks': 20, 'version_rows': 5, 'fast_regression': current,
              'case_identities_unchanged': True, 'pdf_pages': len(pages), 'pdf_page_limit': 30,
              'pdf_bytes': pdf.stat().st_size, 'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
              'physical_bounds': pages, 'visual_review': 'pending', 'render_dir': str(out),
              'cloud_functions_verified': False, 'deployment_performed': False}
    write(HERE / 'material-check.json', report)
    print(json.dumps({k: report[k] for k in ['passed', 'metric_checks', 'version_rows', 'pdf_pages', 'pdf_sha256']}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--build-dir', type=Path)
    args = parser.parse_args()
    if args.prepare:
        prepare()
    else:
        assert args.build_dir, '--build-dir must point outside the original data directory'
        build = args.build_dir.resolve()
        assert not build.is_relative_to(ROOT / 'data')
        verify(build)
