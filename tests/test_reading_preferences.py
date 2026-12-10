"""Browser metadata helpers: legacy pages, invalid storage and resizing bounds."""
from pathlib import Path
import subprocess

import pytest


@pytest.mark.parametrize('case', ['legacy', 'invalid', 'unavailable', 'visit', 'bounded_width'])
def test_browser_reading_preferences(case):
    root = Path(__file__).resolve().parents[1]
    script = r'''
const fs=require('node:fs'),ts=require('./frontend/node_modules/typescript'),assert=require('node:assert/strict');
const result={exports:{}};
new Function('exports',ts.transpileModule(fs.readFileSync('frontend/lib/reading-preferences.ts','utf8'),
 {compilerOptions:{module:ts.ModuleKind.CommonJS}}).outputText)(result.exports);
const api=result.exports, values=new Map(), storage={getItem:k=>values.get(k)??null,setItem:(k,v)=>values.set(k,v)};
const cases={
 legacy(){storage.setItem('sg.reading.a','3');assert.deepEqual(api.readingHistory(storage,['a','b']),{a:{page:3,openedAt:0}});},
 invalid(){for(const value of ['NaN','-1','0','1.2','Infinity','<script>']){storage.setItem('sg.reading.a',value);assert.deepEqual(api.readingHistory(storage,['a']),{});}storage.setItem('sg.reading.lastOpened','[123]');storage.setItem('sg.reading.a','4');assert.deepEqual(api.readingHistory(storage,['a']),{a:{page:4,openedAt:0}});},
 unavailable(){const bad={getItem(){throw Error('disabled')},setItem(){throw Error('disabled')}};assert.equal(api.readPreference(bad,'x'),null);api.savePreference(bad,'x','y');assert.deepEqual(api.readingHistory(bad,['a']),{});},
 visit(){storage.setItem('sg.reading.lastOpened','broken json');api.recordReadingVisit(storage,'a',2,12345);assert.deepEqual(api.readingHistory(storage,['a']),{a:{page:2,openedAt:12345}});api.recordReadingVisit(storage,'a',NaN,456);assert.equal(storage.getItem('sg.reading.a'),'2');},
 bounded_width(){assert.equal(api.panelWidth(null,330,280,440),330);assert.equal(api.panelWidth('bad',330,280,440),330);assert.equal(api.panelWidth('Infinity',330,280,440),330);assert.equal(api.panelWidth('9999',330,280,440),440);assert.equal(api.panelWidth('-5',330,280,440),280);assert.equal(api.panelWidth('350',330,280,440),350);}
};cases[process.argv[1]]();
'''
    completed = subprocess.run(['node', '-e', script, case], cwd=root, capture_output=True, encoding='utf-8')
    assert completed.returncode == 0, completed.stdout + completed.stderr
