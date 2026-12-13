import sys,urllib.parse
logo=open('/tmp/web/logo.svg').read().replace('fill="#14171f"','fill="currentColor"').replace('width="456" height="124"','width="456" height="124" aria-hidden="true"')
icon=open('/tmp/web/icon.svg').read()
src,dst=sys.argv[1],sys.argv[2]
t=open(src).read().replace('{{LOGO}}',logo).replace('{{ICONURI}}',urllib.parse.quote(icon))
open(dst,'w').write(t)
