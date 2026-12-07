"""Frozen static gate: adapted R1/R2b from WS1 quan_sat; no module side effects.
JSONL input: instance_id, project, scenario (Gherkin string), produced_files[].code.
Reports warnings only; never changes test or expectation.
"""
import ast
import json
import re
import sys

def examples(g):
    header=None
    for line in g.splitlines():
        if line.strip().startswith('Examples:'): header=None
        if not line.strip().startswith('|'): continue
        cells=[c.strip() for c in line.strip().strip('|').split('|')]
        if header is None: header=cells
        elif len(cells)==len(header): yield dict(zip(header,cells))

def warnings(row):
    result=[]
    for file in row['produced_files']:
        code=file.get('code') or ''
        if row['project']=='python-docx':
            try: tree=ast.parse(code)
            except SyntaxError:
                result.append('python_syntax'); continue
            for node in ast.walk(tree):
                if isinstance(node,ast.Attribute) and isinstance(node.ctx,ast.Store) and isinstance(node.value,ast.Name) and node.value.id=='context' and node.attr in ('table','text','feature','scenario'):
                    result.append('reserved_context_attribute')
        else:
            if re.search(r'new\s+(Algod|Indexer)Client\(\s*"[^"]*/v2',code) or (0<=code.find('getRequestUrl(')<code.rfind('.execute(')):
                result.append('R1_lap_path')
            for ex in examples(row['scenario']):
                if 'path' not in ex: continue
                for col,val in ex.items():
                    if col=='path' or val not in ('false','0') or f'{col}=' in ex['path']: continue
                    parts=re.split(r'[-_ ]+',col); method=parts[0]+''.join(x[:1].upper()+x[1:] for x in parts[1:])
                    for m in re.finditer(r'\.'+re.escape(method)+r'\(([^;]*?)\)\s*[;.)]',code):
                        vs=[v for v in re.findall(r'[A-Za-z_]\w*',m[1]) if v not in ('Boolean','Long','Integer','valueOf','parseBoolean','parseLong','parseInt','String')]
                        if vs and not any(re.search(r'\bif\s*\(.*\b'+re.escape(v)+r'\b',code) for v in vs): result.append('R2b_mac_dinh_setter')
    return sorted(set(result))

if __name__=='__main__':
    for line in open(sys.argv[1]):
        r=json.loads(line)
        print(json.dumps({'instance_id':r['instance_id'],'warnings':warnings(r)}))
