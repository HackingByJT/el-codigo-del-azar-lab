from lxml import html
import sys,re
for f in sys.argv[1:]:
 a=html.fromstring(open(f,'rb').read().decode('utf8','ignore'))
 for x in a.xpath('//script|//style'):x.drop_tree()
 open('/tmp/'+f.split('/')[-1]+'.txt','w').write(' '.join(a.text_content().split()))
