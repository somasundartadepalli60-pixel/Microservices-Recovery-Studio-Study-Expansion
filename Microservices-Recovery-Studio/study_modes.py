from study.mode import Mode, factor, target
from engine import simulate

def metrics(result):
    rows=result['timeline']
    return {'availability':result['availability'],'success':result['success'],'failed':result['failed'],
            'attempts':result['attempts'],'peak_failed':max(r['failed'] for r in rows),
            'min_online':min(r['up'] for r in rows),'breaker_open_ticks':sum(r['states'].count('open') for r in rows),
            'retry_amplification':result['attempts']/result['total'] if result['total'] else None}
MODES={'recovery':Mode('Service recovery',simulate,metrics,
       ('availability','success','failed','attempts','peak_failed','min_online','breaker_open_ticks','retry_amplification'),
       {'services':6,'ticks':40,'traffic':40,'capacity':12,'failure':.08,'recovery':.35,
        'seed':42,'policy':'round-robin','retries':1},
       (factor('/policy','round-robin','least-load','random'),factor('/retries',0,1,2)),
       (target('availability','min',80),target('retry_amplification','max',2)))}
