import yaml,sys
d=yaml.safe_load(open(__import__('os').environ.get('BASE','base-ovq7.yaml')))
out=sys.argv[1]
for kv in sys.argv[2:]:
    k,v=kv.split('='); v=yaml.safe_load(v); node=d['design']; ks=k.split('.')
    for kk in ks[:-1]: node=node[kk]
    if ks[-1] not in node: node[ks[-1]]={'v':v,'range':[0,15],'type':'float'}
    node[ks[-1]]['v']=v
yaml.safe_dump(d,open(out,'w'),sort_keys=False)
