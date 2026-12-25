# Python 3.10+ | Windows | No dependencies
import json, webbrowser, secrets, urllib.request as net, urllib.error as err
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE="""<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Duo • שיחה בשניים</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f5f9;color:#20263c;font:16px/1.6 Arial}
main,header{max-width:1080px;margin:auto;padding:20px}header,.row{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
header{padding-top:32px}strong{font:bold 30px Arial;letter-spacing:-1px}strong i{color:#6251db}
main{display:grid;grid-template-columns:320px 1fr;gap:22px;padding-top:0}
section,aside{background:white;border:1px solid #e1e3ec;border-radius:22px;padding:22px}
aside{align-self:start}section{display:flex;flex-direction:column;min-height:600px}
label,summary{font-weight:bold;display:block;margin:12px 0 5px}summary{cursor:pointer;color:#5748bf}
input,textarea,select,button{border-radius:11px;border:1px solid #d8dbe7;padding:10px;font:inherit;width:100%;background:white;color:inherit}
textarea{resize:vertical;display:block}button{width:auto;font-weight:bold;cursor:pointer}button:hover{background:#eeecff}button:disabled{opacity:.5;cursor:default}
#go{width:100%;background:#5544cd;color:white;border:0;margin-top:14px;padding:13px}
small,#status,p{color:#626982}a{color:#5947c2}#feed{height:52vh;overflow:auto;flex:1 0 380px;padding:12px 0;overflow-wrap:anywhere}
article{white-space:pre-wrap;background:#e8f7f3;border-radius:16px;padding:14px;margin:14px 0 14px 8%}
article b{display:block;color:#007659}article.c{background:#edf3ff;margin:14px 8% 14px 0}article.c b{color:#274dbe}
article.u{background:#f0eeff;margin:10px 0}article.u b{color:#5544cd}
#empty{text-align:center;padding:90px 4% 0}#empty span{display:inline-block;border-radius:50%;background:#097e69;color:white;font:bold 25px/68px Arial;width:68px;border:3px solid white}
#empty span+span{background:#4971df;margin-right:-10px}#status{padding:10px 0;border-top:1px solid #eee}
[hidden]{display:none!important}#manual{background:#f4f5fa;padding:10px;border-radius:14px}
@media(max-width:760px){main{display:block}aside{margin-bottom:12px}}
</style>
<header><strong dir="ltr">Duo<i>.</i></strong><div>שיחה בשניים &nbsp; / &nbsp; GPT × Gemini</div><button id="reset">שיחה חדשה</button></header>
<main><aside>
<b>הגדרת שיחה</b>
<label for="topic">על מה מדברים?</label>
<textarea id="topic" rows="4" maxlength="4000" placeholder="למשל, איך לשפר את איכות הקול בקו טלפוני עם בינה מלאכותית בלי להגדיל את התקציב?"></textarea>
<label for="mode">אופן החיבור</label><select id="mode"><option value="api">אוטומטי עם מפתחות API</option><option value="mix">ג׳מיני אוטומטי + GPT ידני</option><option value="hand">ידני בהעתקה והדבקה</option></select>
<div id="keys">
<div id="openai"><label for="oa"><a href="https://platform.openai.com/api-keys" target="_blank" rel="noreferrer">מפתח OpenAI ↗</a></label>
<input type="password" id="oa" dir="ltr" autocomplete="off" placeholder="sk-…"></div>
<label for="an"><a href="https://aistudio.google.com/apikey" target="_blank" rel="noreferrer">מפתח Gemini ↗</a></label>
<input type="password" id="an" dir="ltr" autocomplete="off" placeholder="Gemini API key">
<details><summary>בחירת מודלים</summary>
<input id="g" aria-label="OpenAI model" dir="ltr" value="gpt-5.4-mini"><input id="c" aria-label="Gemini model" dir="ltr" value="gemini-3.1-flash-lite"></details>
<small>במצב אוטומטי מלא ה־API של OpenAI מחויב בנפרד. בג׳מיני העלות תלויה במסלול ובמכסה. השיחה משותפת לשני השירותים. התוכנה אינה שומרת מפתחות בדיסק.</small></div>
<label for="style">סגנון הדיון</label><select id="style"><option>סיעור מוחות משותף</option><option>ויכוח מנומק בין שתי עמדות</option><option>הצעת פתרון וביקורת בונה</option></select>
<label for="count">מספר סבבים</label><select id="count"><option value="1">1 · שתי תשובות</option><option selected value="2">2 · ארבע תשובות</option><option value="3">3 · שש תשובות</option><option value="5">5 · עשר תשובות</option></select>
<button id="go">התחלת שיחה</button></aside>
<section><div class="row"><b id="progress">חדר השיחה</b><div><button id="stop" disabled>השהיה</button> <button id="save" disabled>שמירת טקסט</button></div></div>
<div id="feed"><div id="empty"><span>GPT</span><span>Gem</span><h2>שני מודלים, נושא אחד</h2><p>GPT פותח, ג׳מיני מגיב, ובכל תור המודל קורא את כל מה שנאמר עד כה. בתור האחרון ג׳מיני מסכם גם את המחלוקות.</p></div></div>
<div id="status" role="status">ממתינים לנושא</div>
<div id="manual" hidden><div class="row"><a target="_blank" rel="noreferrer" id="link"></a><button id="copy">העתקת ההנחיה</button></div>
<textarea id="prompt" rows="3" readonly></textarea><textarea id="answer" rows="3" maxlength="10000" placeholder="הדבק כאן את תשובת המודל"></textarea><button id="accept">הוספת התשובה</button></div>
<div class="row"><input style="flex:1" id="note" maxlength="1000" placeholder="הוסף שאלה או כיוון לתור הבא"><button id="add">הוספה</button></div></section></main>
<script>
const $=id=>document.getElementById(id),names=['GPT','Gemini'];
let log=[],n=0,total=0,active=false,busy=false,epoch=0;
const statusMsg=s=>$('status').textContent=s;
function append(w,t){
 log.push(w+' — '+t);
 let a=document.createElement('article'),b=document.createElement('b');
 a.className=w==='Gemini'?'c':w==='GPT'?'':'u';b.textContent=w;a.append(b,document.createTextNode(t));
 $('feed').append(a);$('feed').scrollTop=$('feed').scrollHeight;$('save').disabled=false
}
function manual(){return $('mode').value==='hand'||($('mode').value==='mix'&&n%2===0)}
function controls(){
 $('go').disabled=active||busy||!!total&&n>=total;
 $('go').textContent=!total?'התחלת שיחה':n>=total?'השיחה הסתיימה':'המשך השיחה';
 $('stop').disabled=!active;
 for(let i of ['topic','style','count'])$(i).disabled=!!total;
 for(let i of ['oa','an','mode','g','c'])$(i).disabled=active||busy;
 $('manual').hidden=!active||!manual();
 $('add').disabled=!total||n>=total;
 $('progress').textContent=total?'תגובות '+n+' מתוך '+total:'חדר השיחה'
}
function instruction(){
 return 'אתה '+names[n%2]+'. סגנון הדיון: '+$('style').value+'. כתוב בעברית עד 120 מילים, רק את דבריך, ללא כתיבת תור של משתתף אחר. '+(n?'התייחס במפורש לטענה האחרונה והוסף נקודה חדשה. ':'פתח בהצעה קונקרטית ושאלה לג׳מיני. ')+(n===total-1?'סיים בסיכום ההסכמות, המחלוקות והצעד המעשי הבא.':'')+'\\nתמליל השיחה עד עכשיו:\\n'+log.join('\\n\\n')
}
async function turn(){
 let id=epoch,k=n%2,w=names[k];controls();
 if(!active)return;
 if(manual()){
 $('prompt').value=instruction();$('link').href=k?'https://gemini.google.com/app':'https://chatgpt.com/';$('link').textContent='פתיחת '+w+' ↗';statusMsg('העתק את ההנחיה לשיחה חדשה ב־'+w+' והדבק את התשובה כאן.');return}
 busy=true;controls();statusMsg(w+' מכין תשובה…');
 try{
 let res=await fetch('/turn',{method:'POST',headers:{'Content-Type':'application/json','X-Duo':'__TOKEN__'},body:JSON.stringify({k,key:$(k?'an':'oa').value.trim(),model:$(k?'c':'g').value.trim(),text:instruction()})});
 let r=await res.json();if(id!==epoch)return;
 busy=false;if(r.error)throw Error(w+' • '+r.error);
 finish(r.text)
 }catch(e){if(id===epoch){busy=active=false;controls();statusMsg(e.message==='Failed to fetch'?'החיבור לתוכנה נותק. בדוק שחלון התוכנה פתוח.':e.message)}}
}
function finish(t){
 append(names[n%2],t);n++;
 if(n===total){active=false;statusMsg('השיחה הסתיימה. אפשר לשמור את התמליל.')}
 else if(!active)statusMsg('השיחה מושהית');
 controls();if(active)turn()
}
$('mode').onchange=()=>{
 $('keys').hidden=$('mode').value==='hand';
 $('openai').hidden=$('g').hidden=$('mode').value==='mix';
};
$('go').onclick=()=>{
 if($('mode').value==='mix'&&(!$('an').value.trim()||!$('c').value.trim()))return statusMsg('הזן מפתח ודגם של ג׳מיני');
 if(!$('topic').value.trim())return statusMsg('כתוב נושא לשיחה');
 if($('mode').value==='api'&&['oa','an','g','c'].some(i=>!$(i).value.trim()))return statusMsg('מלא את שני המפתחות ושמות המודלים או בחר במצב ידני');
 if(!total){total=2*Number($('count').value);$('feed').replaceChildren();append('נושא',$('topic').value.trim())}
 active=true;turn()
};
$('stop').onclick=()=>{active=false;controls();statusMsg(busy?'ההשהיה תיכנס לתוקף אחרי התשובה הנוכחית':'השיחה מושהית')};
$('add').onclick=()=>{let t=$('note').value.trim();if(t){append('אני',t);$('note').value='';if(active&&!busy)turn()}};
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText($('prompt').value);statusMsg('ההנחיה הועתקה')}catch{$('prompt').select();statusMsg('לחץ Ctrl+C להעתקה')}};
$('accept').onclick=()=>{let t=$('answer').value.trim();if(t){$('answer').value='';finish(t)}};
$('reset').onclick=()=>{
 if(total&&!confirm('למחוק את השיחה? המפתחות יישארו בחלון. בקשה שכבר נשלחה עשויה להיות מחויבת.'))return;
 epoch++;active=busy=false;n=total=0;log=[];$('feed').replaceChildren();for(let i of ['topic','note','answer','prompt'])$(i).value='';$('save').disabled=true;controls();statusMsg('ממתינים לנושא')
};
$('save').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\\ufeff'+log.join('\\n\\n')],{type:'text/plain;charset=utf-8'}));a.download='Duo-Gemini.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)};
controls()
</script></html>"""

TOKEN=secrets.token_urlsafe(32)
class NoRedirect(net.HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def ask(k,key,model,text):
    headers={'Content-Type':'application/json'}
    if k==1:
        import re
        if not re.fullmatch(r'gemini-[A-Za-z0-9._-]+',model):
            raise ValueError()
        url=f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent'
        headers['x-goog-api-key']=key
        data=dict(contents=[dict(role='user',parts=[dict(text=text)])],generationConfig=dict(maxOutputTokens=1600))
    elif k==0:
        url='https://api.openai.com/v1/responses'
        headers['Authorization']='Bearer '+key
        data=dict(model=model,input=text,max_output_tokens=1400,store=False)
    else:
        raise ValueError()
    req=net.Request(url,json.dumps(data).encode(),headers)
    with net.build_opener(NoRedirect).open(req,timeout=90) as response:
        d=json.load(response)
    parts=[dict(type='text',text=p['text']) for p in d['candidates'][0]['content']['parts'] if 'text' in p and not p.get('thought')] if k else [p for item in d['output'] for p in item.get('content',[])]
    out='\n'.join(p['text'] for p in parts if p['type'] in ('text','output_text')).strip()
    if not out:
        raise ValueError()
    return out

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def reply(self,data,kind='application/json'):
        body=data.encode()
        self.send_response(200)
        self.send_header('Content-Type',kind+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path!='/' or self.headers.get('Host')!=self.server.host:
            return self.send_error(404)
        self.reply(PAGE.replace('__TOKEN__',TOKEN),'text/html')
    def do_POST(self):
        if self.path!='/turn' or self.headers.get('Host')!=self.server.host or self.headers.get('Origin')!='http://'+self.server.host or self.headers.get('X-Duo')!=TOKEN:
            return self.send_error(403)
        try:
            length=int(self.headers['Content-Length'])
            if not 0<length<800000: raise ValueError()
            obj=json.loads(self.rfile.read(length))
            if not obj['key'].isascii() or not obj['key'].isprintable(): raise ValueError()
            result=dict(text=ask(**obj))
        except err.HTTPError as e:
            msg={401:'בדוק את המפתח',403:'אין הרשאה או שהגישה חסומה',429:'בדוק מכסה ומגבלת קצב',400:'בדוק מפתח, שם מודל ואורך שיחה',404:'בדוק זמינות המודל',402:'בדוק יתרה'}.get(e.code,'שגיאת שירות. נסה שוב מאוחר יותר')
            result=dict(error=f'{e.code} · {msg}')
        except OSError:
            result=dict(error='בעיית חיבור או זמן המתנה ארוך. בדוק אינטרנט, סינון ותעודות אבטחה.')
        except Exception:
            result=dict(error='בדוק את המפתח ואת שם המודל. לא התקבלה תשובת טקסט תקינה.')
        self.reply(json.dumps(result))

def server():
    s=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    s.host='127.0.0.1:'+str(s.server_port)
    return s

if __name__=='__main__':
    with server() as s:
        url='http://'+s.host+'/'
        print('Duo | Keep this window open. Press Ctrl+C to exit.\n'+url,flush=True)
        webbrowser.open(url)
        try: s.serve_forever()
        except KeyboardInterrupt: pass
