import sys,urllib.parse
r=lambda p:open('/tmp/web/'+p).read()
logo=r('logo.svg').replace('fill="#14171f"','fill="currentColor"').replace('width="456" height="124"','width="456" height="124" aria-hidden="true"')
t=r('template-b.html')
for k,v in {'LOGO':logo,'ICONURI':urllib.parse.quote(r('icon.svg')),'FORMJS':r('form.frag'),'FORMHTML':r('formhtml.frag'),'WA':r('wa.frag')}.items():
  t=t.replace('{{'+k+'}}',v)
assert '{{' not in t
open('/tmp/web/out-b/index.html','w').write(t)
