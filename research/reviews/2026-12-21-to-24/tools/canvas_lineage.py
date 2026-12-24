"""Add validated, allowlisted ACAC canvas provenance without changing existing rows."""
from pathlib import Path
import argparse, copy, hashlib, json, re, struct

SAFE=re.compile(r"[A-Za-z0-9][A-Za-z0-9 ._+-]{0,95}")
HEX=re.compile(r"[0-9a-f]{64}")
GALLERY=re.compile(r"[a-z0-9][a-z0-9-]{2,127}")
MEDIA=re.compile(r"media/[a-z0-9][a-z0-9-]{2,127}\.png")
PNG=b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
def sha(b):return hashlib.sha256(b).hexdigest()
def check(p,message):
    if not p:raise ValueError(message)
def one(rows,k):
    out={}
    for row in rows:
        key=row[k]
        check(key not in out,'Duplicate '+k+': '+key)
        out[key]=row
    return out
def checked_media(root,row,receipt):
    name=row.get('artwork','')
    check(bool(MEDIA.fullmatch(name)),'Noncanonical public image: '+row['id'])
    p=(root/name).resolve()
    check(p.is_relative_to((root/'media').resolve()),'Artwork escapes media')
    b=p.read_bytes()
    check(b[:16]==PNG and len(b)>=33,'Bad PNG')
    dims=struct.unpack('>II',b[16:24])
    check(dims==(row['width'],row['height'])==(receipt['width'],receipt['height']),'Image or manifest dimensions disagree')
    check(sha(b)==receipt['hash'],'Image bytes do not match retained publisher receipt')
    return receipt['hash']
def public_fields(receipt, artwork_hash, generation=None):
    """The only serializer joining private publisher records to public metadata."""
    sid,co=receipt['source_id'],receipt['source_cohort']
    check(isinstance(sid,str) and SAFE.fullmatch(sid) and isinstance(co,str) and SAFE.fullmatch(co),'Unsafe source label')
    check(isinstance(artwork_hash,str) and HEX.fullmatch(artwork_hash),'Invalid artwork digest')
    obj=dict(schema_version=1,source_cohort=co,source_artifact_id=sid,artwork_sha256=artwork_hash)
    if generation is not None:
        batch,job=generation
        check(isinstance(batch,str) and SAFE.fullmatch(batch) and isinstance(job,str) and SAFE.fullmatch(job),'Unsafe generation keys')
        obj.update(source_batch_id=batch,source_job_id=job)
    return obj
def build(catalogue,receipts,root,jobs=None):
    result=copy.deepcopy(catalogue)
    check(result.get('schema_version')==1,'Catalogue schema')
    by=one(receipts,'public_id')
    one(result['entries'],'id')
    used=set()
    eligible=0
    for row in result['entries']:
        id=row['id']
        if row.get('model')!='gpt-6-astra':continue
        eligible+=1
        check(bool(GALLERY.fullmatch(id)) and id in by,'Missing retained publisher row '+id)
        receipt=by[id]
        check(receipt['model']==row['model'] and receipt.get('cohort',receipt['source_cohort'])==row['cohort'],'Publisher identity disagreement')
        h=checked_media(root,row,receipt)
        link=(jobs or {}).get(id)
        if link:
            key=(link['source_batch_id'],link['source_job_id'])
            check(link['proven_job_receipt'] is True and link['source_artifact_id']==receipt['source_id'],'Unproven job origin')
            check(key not in used,'Duplicate exact primary job mapping')
            used.add(key)
        payload=public_fields(receipt,h,key if link else None)
        check('provenance' not in row or row['provenance']==payload,'Existing provenance conflict')
        row['provenance']=payload
    check(eligible>0 and len(used)==len(jobs or {}),'Unexpected exact job rows')
    return result
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('site_acac',type=Path);ap.add_argument('publisher_manifest',type=Path)
    ap.add_argument('staged_catalogue',type=Path);ap.add_argument('--verified-jobs',type=Path)
    a=ap.parse_args()
    rd=lambda p:json.loads(p.read_text('utf-8-sig'))
    data=rd(a.site_acac/'catalogue.json')
    out=build(data,rd(a.publisher_manifest)['rows'],a.site_acac,
              one(rd(a.verified_jobs),'public_id') if a.verified_jobs else None)
    assert all({k:v for k,v in y.items() if k!='provenance'}==x for x,y in zip(data['entries'],out['entries'],strict=True))
    with a.staged_catalogue.open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
    print('catalogue rows:',len(out['entries']),'provenance rows:',sum('provenance' in r for r in out['entries']),
          'exact generation rows:',sum('source_job_id' in r.get('provenance',{}) for r in out['entries']))
if __name__=='__main__': main()
