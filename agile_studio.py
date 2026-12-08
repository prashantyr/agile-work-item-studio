#!/usr/bin/env python3
"""Generate an editable Agile backlog from a requirements JSON document."""
import json,sys
from pathlib import Path

def build(req):
    if not req.get('outcome') or not req.get('personas'):
        raise ValueError('outcome and personas are required')
    epic={'id':'EP-1','type':'Epic','title':req['outcome']}
    items=[epic]
    for n,persona in enumerate(req['personas'],1):
        story=f'US-{n}'
        items.append({'id':story,'type':'User Story','parent':'EP-1','title':f'As a {persona}, I want {req["capability"]}, so that {req["outcome"]}', 'acceptance_criteria':[f'Given an authorized {persona}, when the capability is used, then the expected result is observable','Given invalid input, when submitted, then an actionable error is shown']})
        items.append({'id':f'T-{n}','type':'Task','parent':story,'title':'Implement and test the capability'})
        items.append({'id':f'ST-{n}','type':'Subtask','parent':f'T-{n}','title':'Add automated acceptance tests'})
    return {'source':req,'work_items':items,'review_required':True}

if __name__=='__main__':
    if len(sys.argv)!=3: sys.exit('Usage: python3 agile_studio.py requirements.json backlog.json')
    Path(sys.argv[2]).write_text(json.dumps(build(json.loads(Path(sys.argv[1]).read_text())),indent=2))
