import sys,yaml
sys.argv=[sys.argv[0]]+sys.argv[1:]
files=sys.argv[1:]
sys.path.insert(0,'D:/herramientas/gc-out/v25tools'); import scan
for f in files:
    d=yaml.safe_load(open(f))['design']; m=scan.meas(d)
    print(f.split('/')[-1],' '.join('%s %.1f'%(k,v) for k,v in m.items() if k not in ('ease','hol')))
