"""Idempotent WS6-only publication and authorized GitHub scoring requests.

Uses the existing Git credential helper in memory; never writes/logs credentials.
If unattended API auth is unavailable, keep an outbox for the connected tool.
"""
import base64
import hashlib
import json
import os
import re
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from operations import HERE, ROOT, now, write_json, event

REPO='hoangdv2429/Principles-and-Techniques-of-Program-Analysis'
API='https://api.github.com/repos/'+REPO


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git(*args,check=True):
    p=subprocess.run(['git',*args],cwd=ROOT,text=True,capture_output=True,
                     env=dict(os.environ,GIT_TERMINAL_PROMPT='0'),timeout=180)
    if check and p.returncode:
        raise RuntimeError('git '+args[0]+' failed: '+p.stderr[-800:])
    return p


def commit_push(label):
    if git('branch','--show-current').stdout.strip()!='ws6-viet':
        raise RuntimeError('Publication only on ws6-viet')
    if git('diff','--cached','--name-only').stdout.strip():
        raise RuntimeError('Existing staged changes must be preserved')
    from log_archive import refresh, load_manifest, GROUPS, LOGS
    refresh()
    # Archives are local-only. Publish a small checksum receipt, never stage ZIPs.
    rows=load_manifest()
    write_json(HERE/'receipts/local_log_archive.json',dict(
        timestamp=now(),raw_files=len(rows),raw_bytes=sum(r['bytes'] for r in rows),
        local_only=True,baseline='receipts/log_archive_baseline.json',
        files=[dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha(p))
               for p in [LOGS/'manifest.jsonl',*(LOGS/(g+'_logs.zip') for g in GROUPS)]],
        note='Preserve local evidence until separately reviewed final handover; Git alone does not contain new raw logs.'))
    paths=git('ls-files','--cached','--others','--exclude-standard','-z','--',str(HERE.relative_to(ROOT))).stdout.split('\0')
    forbidden={'auth.json','codex-home','.env','.git','.masterba'}
    patterns=[rb'\bsk-[A-Za-z0-9_-]{30,}',rb'\beyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}',rb'-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----']
    for name in filter(None,paths):
        p=ROOT/name
        if not p.is_file():
            continue
        if not name.startswith('work/WS6-viet/') or forbidden.intersection(p.parts):
            raise RuntimeError('Forbidden publication path')
        data=p.read_bytes()
        if any(re.search(pattern,data) for pattern in patterns):
            raise RuntimeError('Credential pattern requires review in '+name+'; values not logged')
    git('add','--',str(HERE.relative_to(ROOT)))
    changed=git('diff','--cached','--name-only').stdout.splitlines()
    if any(not p.startswith('work/WS6-viet/') for p in changed):
        raise RuntimeError('Non-WS6 staged path')
    if changed:
        git('commit','-q','-m','WS6 BG-09: '+label)
    git('push','origin','ws6-viet')
    return git('rev-parse','HEAD').stdout.strip()


def credential_header():
    p=subprocess.run(['git','credential','fill'],cwd=ROOT,input='protocol=https\nhost=github.com\n\n',
        capture_output=True,text=True,timeout=20,env=dict(os.environ,GIT_TERMINAL_PROMPT='0'))
    if p.returncode:
        raise RuntimeError('Noninteractive GitHub credential helper unavailable')
    values=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
    if not values.get('username') or not values.get('password'):
        raise RuntimeError('No existing GitHub credential; use connected-tool outbox')
    return 'Basic '+base64.b64encode((values['username']+':'+values['password']).encode()).decode()


def api(path,method='GET',body=None,auth=None):
    headers={'Accept':'application/vnd.github+json','User-Agent':'WS6-BG09-publisher'}
    if auth:
        headers['Authorization']=auth
    data=json.dumps(body).encode() if body is not None else None
    request=urllib.request.Request(API+path,headers=headers,data=data,method=method)
    try:
        with urllib.request.urlopen(request,timeout=45) as response:
            return json.load(response)
    except urllib.error.HTTPError as e:
        raise RuntimeError('GitHub API '+method+' '+path.split('?')[0]+' returned '+str(e.code)) from None


def deliver(request_path,commit):
    request_path=Path(request_path)
    request=json.loads(request_path.read_text())
    digest=sha(request_path)
    target=HERE/'receipts/deliveries'/(request_path.stem+'.json')
    if target.exists():
        prior=json.loads(target.read_text())
        if prior['request_sha256']!=digest:
            raise RuntimeError('A delivered request changed')
        return prior
    marker='<!-- BG09:'+digest+' -->'
    outbox=HERE/'requests/outbox'/(request_path.stem+'.json')
    write_json(outbox,dict(request=str(request_path.relative_to(ROOT)),request_sha256=digest,commit=commit,status='pending_delivery'))
    try:
        auth=credential_header()
        opened=api('/pulls?state=open&base=main&head='+urllib.parse.quote('hoangdv2429:ws6-viet'),auth=auth)
        body=('@leeduy0403 @hoangdv2429 nhờ chuyển máy chính theo quy trình kiểm/merge: '
              +request['batch']+' '+request['arm']+' '+request['stage']+'.\n\n'
              'Run-id `'+request['run_id']+'`. Commit `'+commit+'`. '
              '[Request có command/hash](https://github.com/'+REPO+'/blob/'+commit+'/'+str(request_path.relative_to(ROOT))+').\n\n'
              'Giữ mẫu/model/ngân sách và cấu hình cũ trong bwrap; một worker máy Việt. '
              +('Candidate cuối đã khoá cả hai nhánh; chấm full pool và trả dữ liệu thô. ' if request['stage']=='full' else 'G4 chỉ chấm đúng S_i đã khoá, không full pool. ')
              +'Không đưa feedback sang prompt sinh đầu lô khác.\n\n'+marker)
        if opened:
            pr=opened[0]
            # Reconcile an ambiguous prior POST before sending another notification.
            comments=api('/issues/'+str(pr['number'])+'/comments?per_page=100',auth=auth)
            found=next((c for c in comments if marker in c.get('body','')),None)
            if marker in pr.get('body',''):
                url=pr['html_url']
            elif found:
                url=found['html_url']
            else:
                url=api('/issues/'+str(pr['number'])+'/comments','POST',{'body':body},auth)['html_url']
        else:
            pr=api('/pulls','POST',{'head':'ws6-viet','base':'main','title':'WS6 BG-09: '+request['batch']+' '+request['stage'],'body':body},auth)
            url=pr['html_url']
        record=dict(schema='bg09-delivery/1',request=str(request_path.relative_to(ROOT)),request_sha256=digest,
            artifact_commit=commit,pr=pr['number'],url=url,posted_at=now(),channel='GitHub; existing credential helper',status='posted; awaiting receipt')
        write_json(target,record)
        write_json(outbox,dict(**record,outbox_status='delivered'))
        event('request_delivered',request=request_path.name,pr=pr['number'],url=url)
        return record
    except Exception as exc:
        write_json(outbox,dict(request=str(request_path.relative_to(ROOT)),request_sha256=digest,
            commit=commit,status='pending_connected_tool_delivery',error=str(exc)))
        event('publication_outbox_pending',request=request_path.name,error=str(exc))
        return None
