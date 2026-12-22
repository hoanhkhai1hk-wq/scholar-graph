"""Revalidate archived final claims, excluding retrieval and generation."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))
from item02.run_cases import CASES
from scholar_graph.errors import PipelineError
from scholar_graph.validation import ContractGate
from scholar_graph.workspace_research import validate_research


def replay(root):
    gate, rows = ContractGate(), []
    for name, papers, question in CASES:
        path = root/'answers-final'/(name+'.sse')
        data = path.read_text(encoding='utf8').split('event: final\ndata: ')[-1].splitlines()[0]
        final = json.loads(data)
        bundles = [{key.replace('-', '_'): json.loads((root/'records'/'papers'/pid/(key+'.json')).read_bytes())
                    for key in ('paper-meta','chunks','reference-entries','citation-links')} for pid in papers]
        evidence = {}

        def strip_anchor(c):
            anchor = c.pop('anchor')
            # An archived ID can cite multiple exact spans. The full candidate window
            # was not archived. Check each span separately against the original chunk.
            c['evidence_id'] = f"span{len(evidence)+1}"
            item = dict(anchor=anchor, paper_id=anchor['paper_id'], evidence_id=c['evidence_id'], quote=c['quote'])
            evidence[item['evidence_id']] = item

        for paragraph in final['paragraphs']:
            for citation in paragraph['citations']:
                strip_anchor(citation)
        for calc in final['calculations']:
            del calc['method'], calc['result']
            for operand in calc['operands']:
                strip_anchor(operand)
        calls = final['metadata']['model_calls']
        row = dict(case=name, historical_response=any(c['http_status'] == 200 for c in calls),
                   historical_refusal=final['refused'], checked_spans=len(evidence))
        try:
            checked = validate_research({k: final[k] for k in ('paragraphs','refused','calculations')},
                                        list(evidence.values()), bundles, gate, question)
            row.update(accepted=True, same_paragraphs=all(a['text']==b['text'] for a,b in
                       zip(checked['paragraphs'], final['paragraphs'], strict=True)))
        except PipelineError as e:
            row.update(accepted=False, reason=e.message)
        rows.append(row)
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('archive', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    results = replay(args.archive)
    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf8')
    print(len(results), 'archived responses')
    print([r for r in results if not r.get('same_paragraphs')])
