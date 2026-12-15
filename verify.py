from solution import *
import subprocess,sys

assert total(1,2,3,'sum')==6
assert total(-2,3,4,'product')==-24
assert total(0,3,4,'product')==0
assert select_value(-3,-1,-2,'max')==-1
assert select_value(-3,-1,-2,'min')==-3
assert select_value(1,4,7,'mean')==4
assert select_value(2,2,2,'max')==2
for unit,meters in [('miles',1609.344),('inches',0.0254),('yards',0.9144)]:
    assert abs(convert_meters(meters,unit)-1)<1e-12
    assert convert_meters(0,unit)==0
for f,args in [(total,(1,2,3,'oops')),(select_value,(1,2,3,'oops')),(convert_meters,(1,'oops')),(convert_meters,(-1,'miles'))]:
    try: f(*args)
    except ValueError: pass
    else: raise AssertionError('Expected validation failure')

cases=[(1, '1\n2\n3\nsum\n', '6\n'), (1, '2\n3\n4\nproduct\n', '24\n'), (2, '-3\n-1\n-2\nmax\n', '-1\n'), (2, '1\n4\n7\nmean\n', '4\n'), (3, '0.9144\nyards\n', '1\n')]
for task,stdin,expected in cases:
    result=subprocess.run([sys.executable,'solution.py',str(task)],input=stdin,text=True,capture_output=True,encoding='utf-8')
    assert result.returncode==0,(task,result.stderr)
    assert result.stdout==expected,(task,result.stdout,expected)
print('PASS: functional checks and all '+str(len(cases))+' CLI scenarios')
