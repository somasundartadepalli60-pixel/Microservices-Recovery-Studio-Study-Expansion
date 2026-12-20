"""Deterministic discrete-tick microservice recovery model."""
import random

def simulate(config):
    if not isinstance(config, dict):
        raise ValueError('Expected configuration object')
    n=config.get('services',6); ticks=config.get('ticks',40); seed=config.get('seed',1)
    traffic=config.get('traffic',40); capacity=config.get('capacity',12)
    failure=config.get('failure',0.08); recovery=config.get('recovery',0.35)
    policy=config.get('policy','round-robin'); retries=config.get('retries',1)
    for value,low,high in [(n,2,30),(ticks,1,200),(seed,0,1000000),(traffic,0,500),(capacity,1,100),(retries,0,3)]:
        if type(value) is not int or not low<=value<=high: raise ValueError('Integer parameter outside allowed range')
    for value in (failure,recovery):
        if type(value) not in (int,float) or not 0<=value<=1: raise ValueError('Probability outside allowed range')
    if policy not in ('round-robin','least-load','random'): raise ValueError('Unknown routing policy')
    rng=random.Random(seed); up=[True]*n; cooldown=[0]*n; streak=[0]*n; rows=[]; cursor=0
    for tick in range(ticks):
        events=[]; loads=[0]*n
        for i in range(n):
            if cooldown[i]: cooldown[i]-=1
            if up[i] and rng.random()<failure:
                up[i]=False; events.append(f'Service {i+1} failed')
            elif not up[i] and rng.random()<recovery:
                up[i]=True; streak[i]=0; events.append(f'Service {i+1} recovered')
        success=0; attempts=0; blocked=0
        for request in range(traffic):
            for attempt in range(retries+1):
                eligible=[i for i in range(n) if not cooldown[i]]
                if not eligible: blocked+=1; break
                if policy=='least-load': i=min(eligible,key=lambda j:loads[j])
                elif policy=='random': i=rng.choice(eligible)
                else: i=eligible[cursor%len(eligible)]; cursor+=1
                attempts+=1
                if up[i] and loads[i]<capacity:
                    loads[i]+=1; success+=1; streak[i]=0; break
                streak[i]+=1
                if streak[i]>=3:
                    cooldown[i]=3; streak[i]=0; events.append(f'Circuit {i+1} opened')
        rows.append(dict(tick=tick+1,success=success,failed=traffic-success,attempts=attempts,blocked=blocked,up=sum(up),loads=loads,states=['open' if cooldown[i] else 'healthy' if up[i] else 'down' for i in range(n)],events=events))
    total=traffic*ticks; successes=sum(r['success'] for r in rows)
    return dict(config=config, timeline=rows, total=total, success=successes, failed=total-successes, availability=round(100*successes/total,2) if total else None, attempts=sum(r['attempts'] for r in rows))
