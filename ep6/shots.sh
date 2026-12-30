python3 -c "
import json,sys;T=json.load(open('times.json'));print(*[round(T[a.split(':')[0]]+float(a.split(':')[1]),3) for a in sys.argv[1:]])" "$@"
