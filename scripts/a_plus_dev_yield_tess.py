#!/usr/bin/env python3
"""Evaluate deterministic A+ diagnostic rankings on open Phase 3 development batches.

This is a development diagnostic only. It reads open development/threshold labels to choose a
candidate rule; it must not be used on Phase 5 sealed rows until the rule is frozen and hashed.
"""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
from transitsieve.phase3.dev_batches import BATCHES, METHOD
from transitsieve.phase2.decide import decide
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

TEMPLATE = "b4421eecc379"

def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument('--cache',type=Path,default=Path('cache-tess')); ap.add_argument('--threshold',type=float,nargs='+',default=[2,3,4]); ap.add_argument('--crowd',type=float,nargs='+',default=[0.8,0.9]); a=ap.parse_args()
    store=RecordStore(a.cache/'records'); sealed=SealedLedger(a.cache/'sealed')
    signals={r.key:r.payload for r in store.records('Signal')}
    positive={}
    for r in sealed.records('EvaluationRow'):
        k=r.key.split('/'); p=r.payload
        if len(k)==8 and k[0]=='tess' and k[1]==METHOD and k[2].startswith('dev-') and p.get('match')=='strict' and p.get('signal') is not None:
            if (p.get('kind')=='injected' and p.get('variant')=='inj') or (p.get('kind')=='catalogue' and p.get('stratum')=='confirmed'):
                positive[(k[2],int(p['tic']),str(p['variant']),int(p['signal']))]=True
    batches=[b for b in BATCHES if store.get('Ranking',f'A/{METHOD}/{b}/{TEMPLATE}')]
    results=[]
    for th in a.threshold:
      for crowd in a.crowd:
        oa=[]; op=[]; ob=[]; sets=[]; ap_sets=[]; bp_sets=[]
        for b in batches:
          ar=store.get('Ranking',f'A/{METHOD}/{b}/{TEMPLATE}').payload['order']; br=store.get('Ranking',f'B/{METHOD}/{b}/{TEMPLATE}').payload['order']
          curve={r.key.split('/',1)[1]:(int(r.payload['kic']),str(r.payload['variant'])) for r in sealed.records('Pseudonym') if r.key.startswith(b+'/')}
          def key(pid):
            base,n=pid.rsplit('-',1); tic,var=curve[base]; s=signals[f'tess/{METHOD}/{tic}/{var}/{n}'];
            vals=[s.get('odd_even_sigma'),s.get('secondary_sigma'),(s.get('centroid') or {}).get('significance_sigma')]
            contam=(s.get('crowdsap') is not None and s['crowdsap']<crowd) or (s.get('flfrcsap') is not None and s['flfrcsap']<crowd)
            bad=any(isinstance(x,(int,float)) and math.isfinite(x) and x>=th for x in vals) or contam
            return (1 if bad else 0,-float(s.get('sde',-1e9)),-float(s.get('snr') if isinstance(s.get('snr'),(int,float)) else -1e9),pid)
          pr=sorted(ar,key=key)
          def ispos(pid):
            base,n=pid.rsplit('-',1); tic,var=curve[base]; return positive.get((b.split('-')[0] if False else ('dev-pilot' if int(b.split('-')[-1])<=5 else 'dev-threshold'),tic,var,int(n)),False)
          # Evaluation keys' sample is explicit from batch number.
          sample='dev-pilot' if int(b.split('-')[-1])<=5 else 'dev-threshold'
          def ispos(pid):
            base,n=pid.rsplit('-',1); tic,var=curve[base]; return positive.get((sample,tic,var,int(n)),False)
          ps={p for p in ar if ispos(p)}; sets.append(ps); oa.append(ar); op.append(pr); ob.append(br); ap_sets.append(ps); bp_sets.append({p for p in br if ispos(p)})
        d=decide(op,oa,sets)
        results.append({'threshold':th,'crowd':crowd,'batches':len(batches),'a_top20':sum(len(set(x[:20])&s) for x,s in zip(oa,sets)),'a_plus_top20':sum(len(set(x[:20])&s) for x,s in zip(op,sets)),'b_top20':sum(len(set(x[:20])&s) for x,s in zip(ob,sets)),'a_plus_vs_a':decide(op,oa,sets),'b_vs_a_plus':decide(ob,op,sets)})
    print(json.dumps({'batches':batches,'results':results},indent=2))
if __name__=='__main__': raise SystemExit(main())
