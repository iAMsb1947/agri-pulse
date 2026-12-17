"""Refresh public data; retain previous snapshots if feeds fail."""
import json, os, datetime as dt, urllib.request as u, urllib.parse as p, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path
now=dt.datetime.now(dt.timezone.utc); stamp=now.isoformat(); path=Path('site/data.json')
def request(url):
    req=u.Request(url,headers={'User-Agent':'AgriPulse educational dashboard/1.0','Accept':'*/*'})
    with u.urlopen(req,timeout=25) as r:return r.read()
def get(url):return json.loads(request(url))
try: data=json.loads(path.read_text())
except Exception:data={}
try: data.update(get(os.environ['PREVIOUS_DATA_URL']))
except Exception:pass
def attempt(key,fn):
    try:
        x=fn()
        if x:data[key]=x
    except Exception as e:print(f'{key} update failed: {type(e).__name__}')
def news(query):
    url='https://news.google.com/rss/search?'+p.urlencode({'q':query,'hl':'en-IN','gl':'IN','ceid':'IN:en'})
    root=ET.fromstring(request(url));items=[]
    for i in root.findall('./channel/item'):
        try: date=parsedate_to_datetime(i.findtext('pubDate')).isoformat()
        except Exception:continue
        items.append(dict(title=i.findtext('title'),url=i.findtext('link'),source=i.findtext('source'),date=date))
    items.sort(key=lambda x:x['date'],reverse=True)
    return {'items':items[:15],'fetched':stamp} if items else None
attempt('india',lambda:news('India (agriculture OR mandi OR crops OR agribusiness OR food processing) when:3d'))
attempt('global',lambda:news('(global agriculture OR grain trade OR food security OR palm oil OR fertilizer) when:3d'))
def trade():
    base='https://comtradeapi.un.org/public/v1/preview/C/A/HS?'
    def fetch(year,codes,partners,flows):
        q={'reporterCode':699,'period':year,'partnerCode':partners,'cmdCode':codes,'flowCode':flows,'partner2Code':0,'customsCode':'C00','motCode':0,'maxRecords':500,'includeDesc':'true'}
        return get(base+p.urlencode(q)).get('data',[])
    for year in [now.year-1,now.year-2,now.year-3]:
        rows=fetch(year,'1006,1001,1005,1201,1511,1701,5201,3102','0','X,M')
        if not rows:continue
        partners=[]
        for code,ids,flow in [('1006','784,682,364,368,50,840','X'),('1511','360,458,764','M')]:
            try:partners.extend(fetch(year,code,ids,flow))
            except Exception:pass
        return {'year':year,'rows':rows,'partners':partners,'fetched':stamp}
try: age=now-dt.datetime.fromisoformat(data['trade']['fetched'])
except Exception: age=dt.timedelta(days=999)
if age>dt.timedelta(days=1):attempt('trade',trade)
def mandi():
    key=os.environ.get('MANDI_API_KEY')
    if not key:return None
    q={'api-key':key,'format':'json','limit':40,'filters[state]':'Maharashtra','filters[district]':'Nagpur'}
    rows=get('https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070?'+p.urlencode(q)).get('records',[])
    return {'rows':rows,'fetched':stamp} if rows else None
attempt('mandi',mandi)
data['generated']=stamp;path.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
