import os, json, html
BASE='https://huain12.github.io/bold-text-generator'
OUT='_site'
ADS=[('6755d3ffc65410494851128eed08e20b',728,90),('be7ffe4332e1e87ba5976d1004d75a06',300,250),('73de99ec7568f3a08118aeb1ed71efd3',468,60),('d90710f9bdbdefa067ce5533aef09953',320,50),('3e3b26fb7e9cc0a75297592d825a96c0',160,600)]
NATIVE='<div class="ad" aria-label="Advertisement"><script async data-cfasync="false" src="https://bauval.org/21/9258b3788e7aa8e4cb4f137ccf185dfb"></script><div id="container-9258b3788e7aa8e4cb4f137ccf185dfb"></div></div>'
POP='<script data-cfasync="false" src="https://abscloud.org/1/fd4664c3eddba4a34bbea98b428331d5"></script>'
SOCIAL='<script data-cfasync="false" src="https://bauval.org/14/88e8881042755d8248bdf68f71172ccb"></script>'
def ad(i):
 k,w,h=ADS[i]
 return '<div class="ad" aria-label="Advertisement"><script>atOptions={\'key\':\''+k+'\',\'format\':\'iframe\',\'height\':'+str(h)+',\'width\':'+str(w)+',\'params\':{}};</script><script src="https://www.highperformanceformat.com/'+k+'/invoke.js"></script></div>'
# slug, english name, primary style, keyword description
TOOLS=[
('','Bold Text Generator','Bold','bold text generator, bold font generator, bold letters copy paste'),
('italic-text-generator','Italic Text Generator','Italic','italic text generator, italic font copy paste'),
('fancy-text-generator','Fancy Text Generator','Script','fancy text generator, fancy font generator copy paste'),
('small-caps-generator','Small Caps Generator','Small Caps','small caps generator, small capital letters copy paste'),
('strikethrough-text','Strikethrough Text Generator','Strikethrough','strikethrough text generator, crossed out text copy paste'),
('upside-down-text','Upside Down Text Generator','Upside Down','upside down text generator, flip text copy paste'),
('bubble-text','Bubble Text Generator','Bubble / Circled','bubble text generator, circled letters copy paste'),
('cursive-text','Cursive Text Generator','Cursive Script','cursive text generator, cursive font copy paste'),
('typewriter-text','Typewriter Text Generator','Typewriter / Monospace','typewriter text generator, monospace font copy paste'),
('zalgo-text','Zalgo Glitch Text Generator','Zalgo / Glitch','zalgo text generator, glitch text copy paste'),
('underline-text','Underline Text Generator','Underline','underline text generator, underlined text copy paste')]
# localized tool names in TOOLS order
TN={
'en':[t[1] for t in TOOLS],
'ur':['بولڈ ٹیکسٹ جنریٹر','اٹالک ٹیکسٹ جنریٹر','فینسی ٹیکسٹ جنریٹر','اسمال کیپس جنریٹر','اسٹرائیک تھرو ٹیکسٹ','الٹا ٹیکسٹ جنریٹر','ببل ٹیکسٹ جنریٹر','کرسیو ٹیکسٹ جنریٹر','ٹائپ رائٹر ٹیکسٹ','زلگو گلچ ٹیکسٹ','انڈر لائن ٹیکسٹ'],
'hi':['बोल्ड टेक्स्ट जेनरेटर','इटैलिक टेक्स्ट जेनरेटर','फैंसी टेक्स्ट जेनरेटर','स्मॉल कैप्स जेनरेटर','स्ट्राइकथ्रू टेक्स्ट','उल्टा टेक्स्ट जेनरेटर','बबल टेक्स्ट जेनरेटर','कर्सिव टेक्स्ट जेनरेटर','टाइपराइटर टेक्स्ट','ज़ाल्गो ग्लिच टेक्स्ट','अंडरलाइन टेक्स्ट'],
'ar':['مولد النص العريض','مولد النص المائل','مولد النص المزخرف','مولد الأحرف الصغيرة','نص يتوسطه خط','مولد النص المقلوب','مولد نص الفقاعات','مولد النص المتصل','نص الآلة الكاتبة','نص زالغو','نص تحته خط'],
'es':['Generador de texto en negrita','Generador de texto en cursiva','Generador de texto elegante','Generador de versalitas','Texto tachado','Generador de texto al revés','Generador de texto burbuja','Generador de texto cursivo','Texto de máquina de escribir','Texto Zalgo','Texto subrayado'],
'fr':['Générateur de texte en gras','Générateur de texte en italique','Générateur de texte fantaisie','Générateur de petites majuscules','Texte barré','Générateur de texte à l’envers','Générateur de texte bulle','Générateur de texte cursif','Texte machine à écrire','Texte Zalgo','Texte souligné'],
'de':['Fett-Text-Generator','Kursiv-Text-Generator','Fancy-Text-Generator','Kapitälchen-Generator','Durchgestrichener Text','Text auf dem Kopf Generator','Bubble-Text-Generator','Schreibschrift-Generator','Schreibmaschinen-Text','Zalgo-Glitch-Text','Unterstrichener Text'],
'it':['Generatore di testo in grassetto','Generatore di testo in corsivo','Generatore di testo elegante','Generatore di maiuscoletto','Testo barrato','Generatore di testo capovolto','Generatore di testo a bolle','Generatore di testo corsivo','Testo macchina da scrivere','Testo Zalgo','Testo sottolineato'],
'pt':['Gerador de texto em negrito','Gerador de texto em itálico','Gerador de texto elegante','Gerador de versaletes','Texto tachado','Gerador de texto de cabeça para baixo','Gerador de texto bolha','Gerador de texto cursivo','Texto de máquina de escrever','Texto Zalgo','Texto sublinhado'],
'bn':['বোল্ড টেক্সট জেনারেটর','ইটালিক টেক্সট জেনারেটর','ফ্যান্সি টেক্সট জেনারেটর','স্মল ক্যাপস জেনারেটর','স্ট্রাইকথ্রু টেক্সট','উল্টো টেক্সট জেনারেটর','বাবল টেক্সট জেনারেটর','কার্সিভ টেক্সট জেনারেটর','টাইপরাইটার টেক্সট','জালগো গ্লিচ টেক্সট','আন্ডারলাইন টেক্সট']}
# code: native, dir, free, copy, copied, placeholder, intro{tool}, how, most searched, all tools
L={
'en':('English','ltr','Free Online','Copy','Copied!','Type your text here…','{tool} converts your plain text into 26 Unicode styles instantly — bold, italic, script, fraktur, double struck, circled and more. Type, preview every style live, then copy and paste anywhere: Instagram, WhatsApp, Facebook, TikTok, Discord, X and bios. No sign-up, no download.','How to use: 1) Type or paste your text. 2) All 26 styles update instantly. 3) Tap Copy on the style you like and paste it anywhere.','Most Searched','All Text Tools'),
'ur':('اردو','rtl','مفت آن لائن','کاپی کریں','کاپی ہو گیا!','اپنا متن یہاں لکھیں…','{tool} آپ کے سادہ متن کو فوراً 26 یونیکوڈ اسٹائلز میں بدل دیتا ہے — بولڈ، اٹالک، اسکرپٹ، فراکچر اور مزید۔ لکھیں، ہر اسٹائل دیکھیں، کاپی کریں اور انسٹاگرام، واٹس ایپ، فیس بک یا ٹک ٹاک پر پیسٹ کریں۔ کوئی سائن اپ نہیں۔','استعمال: 1) متن لکھیں۔ 2) تمام 26 اسٹائل فوراً بن جائیں گے۔ 3) پسندیدہ اسٹائل پر کاپی دبائیں اور کہیں بھی پیسٹ کریں۔','سب سے زیادہ تلاش کردہ','تمام ٹیکسٹ ٹولز'),
'hi':('हिन्दी','ltr','मुफ़्त ऑनलाइन','कॉपी करें','कॉपी हो गया!','अपना टेक्स्ट यहाँ लिखें…','{tool} आपके साधारण टेक्स्ट को तुरंत 26 यूनिकोड स्टाइल में बदल देता है — बोल्ड, इटैलिक, स्क्रिप्ट, फ्रैक्चर और बहुत कुछ। लिखें, हर स्टाइल देखें, कॉपी करें और Instagram, WhatsApp, Facebook या TikTok पर पेस्ट करें। कोई साइन-अप नहीं।','उपयोग: 1) टेक्स्ट लिखें। 2) सभी 26 स्टाइल तुरंत बनेंगे। 3) पसंदीदा स्टाइल पर कॉपी दबाएँ और कहीं भी पेस्ट करें।','सबसे ज़्यादा खोजे गए','सभी टेक्स्ट टूल'),
'ar':('العربية','rtl','مجاني عبر الإنترنت','نسخ','تم النسخ!','اكتب نصك هنا…','{tool} يحوّل نصك العادي فورًا إلى 26 نمط يونيكود — عريض ومائل ومزخرف والمزيد. اكتب، عاين كل نمط، انسخ والصق في إنستغرام وواتساب وفيسبوك وتيك توك. بدون تسجيل.','الاستخدام: 1) اكتب النص. 2) تظهر الأنماط الـ26 فورًا. 3) اضغط نسخ والصق في أي مكان.','الأكثر بحثًا','كل أدوات النص'),
'es':('Español','ltr','Gratis en línea','Copiar','¡Copiado!','Escribe tu texto aquí…','{tool} convierte tu texto en 26 estilos Unicode al instante: negrita, cursiva, script, fraktur y más. Escribe, previsualiza, copia y pega en Instagram, WhatsApp, Facebook o TikTok. Sin registro.','Cómo usar: 1) Escribe tu texto. 2) Los 26 estilos se actualizan al instante. 3) Pulsa Copiar y pega donde quieras.','Más buscados','Todas las herramientas'),
'fr':('Français','ltr','Gratuit en ligne','Copier','Copié !','Écrivez votre texte ici…','{tool} convertit votre texte en 26 styles Unicode instantanément : gras, italique, script, fraktur et plus. Écrivez, prévisualisez, copiez et collez sur Instagram, WhatsApp, Facebook ou TikTok. Sans inscription.','Utilisation : 1) Écrivez votre texte. 2) Les 26 styles se mettent à jour. 3) Cliquez Copier et collez partout.','Plus recherchés','Tous les outils'),
'de':('Deutsch','ltr','Kostenlos online','Kopieren','Kopiert!','Text hier eingeben…','{tool} verwandelt deinen Text sofort in 26 Unicode-Stile: fett, kursiv, Script, Fraktur und mehr. Tippen, Vorschau ansehen, kopieren und auf Instagram, WhatsApp, Facebook oder TikTok einfügen. Ohne Anmeldung.','So geht es: 1) Text eingeben. 2) Alle 26 Stile erscheinen sofort. 3) Kopieren tippen und überall einfügen.','Meistgesucht','Alle Text-Tools'),
'it':('Italiano','ltr','Gratis online','Copia','Copiato!','Scrivi il tuo testo qui…','{tool} converte il tuo testo in 26 stili Unicode all’istante: grassetto, corsivo, script, fraktur e altro. Scrivi, anteprima, copia e incolla su Instagram, WhatsApp, Facebook o TikTok. Senza registrazione.','Come usare: 1) Scrivi il testo. 2) I 26 stili si aggiornano subito. 3) Tocca Copia e incolla ovunque.','Più cercati','Tutti gli strumenti'),
'pt':('Português','ltr','Grátis online','Copiar','Copiado!','Digite seu texto aqui…','{tool} converte seu texto em 26 estilos Unicode instantaneamente: negrito, itálico, script, fraktur e mais. Digite, visualize, copie e cole no Instagram, WhatsApp, Facebook ou TikTok. Sem cadastro.','Como usar: 1) Digite o texto. 2) Os 26 estilos atualizam na hora. 3) Toque em Copiar e cole em qualquer lugar.','Mais pesquisados','Todas as ferramentas'),
'bn':('বাংলা','ltr','ফ্রি অনলাইন','কপি করুন','কপি হয়েছে!','আপনার টেক্সট এখানে লিখুন…','{tool} আপনার সাধারণ টেক্সটকে সঙ্গে সঙ্গে 26টি ইউনিকোড স্টাইলে বদলে দেয় — বোল্ড, ইটালিক, স্ক্রিপ্ট, ফ্রাকচার ও আরও। লিখুন, দেখুন, কপি করে Instagram, WhatsApp, Facebook বা TikTok-এ পেস্ট করুন। সাইন-আপ লাগবে না।','ব্যবহার: 1) টেক্সট লিখুন। 2) 26টি স্টাইল সঙ্গে সঙ্গে তৈরি হবে। 3) কপি চাপুন ও যেকোনো জায়গায় পেস্ট করুন।','সবচেয়ে বেশি খোঁজা','সব টেক্সট টুল')}
INFO=[('about','About Us'),('contact','Contact Us'),('privacy','Privacy Policy'),('terms','Terms of Service'),('disclaimer','Disclaimer')]
def url(lang,slug):
 p=''
 if lang!='en': p+=lang+'/'
 if slug: p+=slug+'/'
 return BASE+'/'+p
def path(lang,slug):
 p=''
 if lang!='en': p+=lang+'/'
 if slug: p+=slug+'/'
 return p
def esc(s): return html.escape(s,quote=True)
def hreflang(slug):
 s=''
 for c in L: s+='<link rel="alternate" hreflang="'+c+'" href="'+url(c,slug)+'">'
 return s+'<link rel="alternate" hreflang="x-default" href="'+url('en',slug)+'">'
def head(lang,slug,title,desc,depth):
 pre='../'*depth
 schema={'@context':'https://schema.org','@type':'WebApplication','name':title,'url':url(lang,slug),'applicationCategory':'UtilitiesApplication','operatingSystem':'Any','offers':{'@type':'Offer','price':'0','priceCurrency':'USD'},'inLanguage':lang,'description':desc}
 faq={'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faqs(lang,title)]}
 return ('<!DOCTYPE html><html lang="'+lang+'" dir="'+L[lang][1]+'"><head><meta charset="utf-8">'
 '<meta name="viewport" content="width=device-width,initial-scale=1">'
 '<title>'+esc(title)+'</title><meta name="description" content="'+esc(desc)+'">'
 '<meta name="robots" content="index,follow,max-image-preview:large">'
 '<link rel="canonical" href="'+url(lang,slug)+'">'+hreflang(slug)+
 '<meta property="og:type" content="website"><meta property="og:title" content="'+esc(title)+'">'
 '<meta property="og:description" content="'+esc(desc)+'">'
 '<meta property="og:url" content="'+url(lang,slug)+'">'
 '<meta name="twitter:card" content="summary"><meta name="twitter:title" content="'+esc(title)+'">'
 '<meta name="msvalidate.01" content="737A5D822EC0D956A1491F20D425B243"><meta name="theme-color" content="#6d28d9">'
 '<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>𝐁</text></svg>">'
 '<link rel="stylesheet" href="'+pre+'style.css">'
 '<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>'
 '<script type="application/ld+json">'+json.dumps(faq,ensure_ascii=False)+'</script>'+POP+SOCIAL+'</head>')
def faqs(lang,name):
 return [
 ('Is '+name+' free?','Yes. It is 100% free, unlimited, with no sign-up and no download.'),
 ('How do I copy the styled text?','Type your text, then tap the Copy button next to any of the 26 Unicode styles and paste it anywhere.'),
 ('Where can I paste bold and fancy text?','Instagram, WhatsApp, Facebook, TikTok, Discord, X (Twitter), YouTube, bios, usernames, captions and messages.'),
 ('Does it work on mobile?','Yes, it is mobile-first and works in any modern phone, tablet or desktop browser.')]
def nav(lang,slug,depth):
 pre='../'*depth; home=pre if depth else './'
 langs=''.join('<a href="'+url(c,slug)+'" hreflang="'+c+'"'+(' class="on"' if c==lang else '')+'>'+L[c][0]+'</a>' for c in L)
 return '<header class="top"><a class="logo" href="'+home+'">𝐁𝐨𝐥𝐝<span>Text</span></a><nav class="langs" aria-label="Language">'+langs+'</nav></header>'
def footer(lang,depth):
 pre='../'*depth
 links=''.join('<a href="'+pre+path(lang,s)+'">'+n+'</a>' for s,n in INFO)
 return '<footer>'+ad(3)+NATIVE+ad(4)+ad(2)+'<nav>'+links+'</nav><p>© 2026 Bold Text Generator · support@example.com</p></footer>'
def tool_page(lang,idx):
 slug,en,primary,kw=TOOLS[idx]; name=TN[lang][idx]; d=L[lang]
 title=name+' – '+d[2]+' | Copy & Paste 26 Styles'
 desc=name+': '+d[6].format(tool=name)[:150]
 depth=path(lang,slug).count('/')
 pre='../'*depth
 tools=''.join('<a href="'+url(lang,t[0])+'">'+TN[lang][i]+'</a>' for i,t in enumerate(TOOLS))
 most=''.join('<li><a href="'+url(lang,t[0])+'">'+t[1].lower()+' copy paste</a></li>' for t in TOOLS)
 faq=''.join('<details><summary>'+esc(q)+'</summary><p>'+esc(a)+'</p></details>' for q,a in faqs(lang,name))
 body=(nav(lang,slug,depth)+ad(0)+'<main><h1>'+esc(name)+'</h1><p class="sub">'+esc(d[6].format(tool=name))+'</p>'
 '<section class="tool"><label for="txt">'+esc(name)+'</label>'
 '<textarea id="txt" rows="3" placeholder="'+esc(d[5])+'">Bold Text</textarea>'
 '<div class="meta"><span id="count"></span><button id="clear" type="button">✕</button></div>'
 '<div id="results" aria-live="polite"></div></section>'+ad(1)+
 '<section><h2>'+esc(d[9])+'</h2><nav class="chips">'+tools+'</nav></section>'
 '<section><h2>'+esc(d[8])+'</h2><ul class="most">'+most+'</ul><p>'+esc(kw)+'</p></section>'
 '<section><h2>How to use</h2><p>'+esc(d[7])+'</p></section>'
 '<section><h2>FAQ</h2>'+faq+'</section></main>'+footer(lang,depth)+
 '<script>document.body.dataset.primary='+json.dumps(primary)+';document.body.dataset.copy='+json.dumps(d[3],ensure_ascii=False)+';document.body.dataset.copied='+json.dumps(d[4],ensure_ascii=False)+'</script>'
 '<script src="'+pre+'app.js" defer></script></body></html>')
 return head(lang,slug,title,desc,depth)+'<body>'+body
def info_page(lang,slug,name):
 d=L[lang]; depth=path(lang,slug).count('/'); title=name+' | Bold Text Generator'
 desc=name+' – Bold Text Generator, free multilingual Unicode text tools. Contact: support@example.com'
 txt={'about':'Bold Text Generator is a free multilingual tool that converts plain text into 26 Unicode styles — bold, italic, script, fraktur, circled and more — in 10 languages, ready to copy and paste anywhere.',
 'contact':'Questions or feedback? Email us at support@example.com and we will reply as soon as we can.',
 'privacy':'We do not collect your text. Conversion happens entirely in your browser. Third-party ads (Adsterra) may use cookies to serve ads; you can disable cookies in your browser settings. Contact: support@example.com',
 'terms':'By using this free tool you agree to use it lawfully. Styled text is provided as-is without warranty. Contact: support@example.com',
 'disclaimer':'This tool is provided for general use. Unicode styles may display differently across devices and apps. Contact: support@example.com'}[slug]
 return (head(lang,slug,title,desc,depth)+'<body>'+nav(lang,slug,depth)+ad(0)+'<main><h1>'+name+'</h1><p class="sub">'+txt+'</p><p>'+esc(d[6].format(tool='Bold Text Generator'))+'</p></main>'+footer(lang,depth)+'</body></html>')
CSS='''*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:linear-gradient(160deg,#0f0a2e,#1e1b4b 45%,#312e81);color:#f5f3ff;min-height:100vh}header.top{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;padding:14px 18px;background:rgba(255,255,255,.06);backdrop-filter:blur(8px);position:sticky;top:0;z-index:5}.logo{font-size:26px;font-weight:800;color:#fff;text-decoration:none}.logo span{color:#fbbf24}.langs{display:flex;flex-wrap:wrap;gap:6px}.langs a,.chips a{color:#e0e7ff;text-decoration:none;background:rgba(255,255,255,.1);padding:6px 11px;border-radius:999px;font-size:14px;transition:.2s}.langs a:hover,.chips a:hover{background:#7c3aed;transform:translateY(-1px)}.langs a.on{background:#f59e0b;color:#111;font-weight:700}main{max-width:900px;margin:auto;padding:22px 16px 40px}h1{font-size:clamp(30px,7vw,52px);line-height:1.1;margin:14px 0;background:linear-gradient(90deg,#fff,#fbbf24,#c4b5fd);-webkit-background-clip:text;background-clip:text;color:transparent;animation:fade .7s ease}.sub{font-size:17px;line-height:1.7;color:#ddd6fe}@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1}}.tool{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15);border-radius:20px;padding:18px;box-shadow:0 20px 50px rgba(0,0,0,.35)}label{font-weight:700}textarea{width:100%;margin-top:10px;font-size:20px;padding:14px;border-radius:14px;border:2px solid #7c3aed;background:#fff;color:#111;resize:vertical}textarea:focus{outline:3px solid #fbbf24}.meta{display:flex;justify-content:space-between;color:#c4b5fd;margin:8px 2px}.meta button{background:#7c3aed;color:#fff;border:0;border-radius:8px;padding:4px 12px;cursor:pointer}.card{display:flex;gap:10px;align-items:center;justify-content:space-between;background:#fff;color:#111;border-radius:14px;padding:13px 15px;margin:10px 0;animation:fade .45s ease}.card small{display:block;color:#7c3aed;font-weight:700;text-transform:uppercase;letter-spacing:.04em}.card .out{font-size:20px;word-break:break-word}.card button{flex:none;background:linear-gradient(90deg,#7c3aed,#db2777);color:#fff;border:0;border-radius:10px;padding:11px 16px;font-weight:700;cursor:pointer;transition:.2s}.card button:active{transform:scale(.94)}.ad{display:flex;justify-content:center;margin:16px auto;max-width:100%;overflow:hidden;min-height:60px}section{margin-top:34px}h2{font-size:26px}.chips{display:flex;flex-wrap:wrap;gap:8px}.most{line-height:2}.most a{color:#fbbf24}details{background:rgba(255,255,255,.08);border-radius:12px;padding:14px 16px;margin:10px 0}summary{cursor:pointer;font-weight:700}footer{text-align:center;padding:26px 16px;background:rgba(0,0,0,.3)}footer nav{display:flex;flex-wrap:wrap;gap:14px;justify-content:center}footer a{color:#ddd6fe}@media(max-width:600px){.card{align-items:flex-start;flex-direction:column}.card button{width:100%}}'''
JS='''const EX={Italic:{h:0x210E},Script:{B:0x212C,E:0x2130,F:0x2131,H:0x210B,I:0x2110,L:0x2112,M:0x2133,R:0x211B,e:0x212F,g:0x210A,o:0x2134},Fraktur:{C:0x212D,H:0x210C,I:0x2111,R:0x211C,Z:0x2128},Double:{C:0x2102,H:0x210D,N:0x2115,P:0x2119,Q:0x211A,R:0x211D,Z:0x2124}};
function R(u,l,d,ex){return t=>[...t].map(c=>{if(ex&&ex[c])return String.fromCodePoint(ex[c]);const n=c.codePointAt(0);if(n>=65&&n<=90)return String.fromCodePoint(u+n-65);if(n>=97&&n<=122)return String.fromCodePoint(l+n-97);if(d&&n>=48&&n<=57)return String.fromCodePoint(d+n-48);return c}).join('')}
function M(map){return t=>[...t].map(c=>map[c]||map[c.toLowerCase()]||c).join('')}
function C(code){return t=>[...t].map(c=>c==' '||c=='\\n'?c:c+code).join('')}
const SC={a:'ᴀ',b:'ʙ',c:'ᴄ',d:'ᴅ',e:'ᴇ',f:'ꜰ',g:'ɢ',h:'ʜ',i:'ɪ',j:'ᴊ',k:'ᴋ',l:'ʟ',m:'ᴍ',n:'ɴ',o:'ᴏ',p:'ᴘ',q:'ǫ',r:'ʀ',s:'ꜱ',t:'ᴛ',u:'ᴜ',v:'ᴠ',w:'ᴡ',x:'x',y:'ʏ',z:'ᴢ'};
const SUP={a:'ᵃ',b:'ᵇ',c:'ᶜ',d:'ᵈ',e:'ᵉ',f:'ᶠ',g:'ᵍ',h:'ʰ',i:'ⁱ',j:'ʲ',k:'ᵏ',l:'ˡ',m:'ᵐ',n:'ⁿ',o:'ᵒ',p:'ᵖ',q:'۹',r:'ʳ',s:'ˢ',t:'ᵗ',u:'ᵘ',v:'ᵛ',w:'ʷ',x:'ˣ',y:'ʸ',z:'ᶻ',0:'⁰',1:'¹',2:'²',3:'³',4:'⁴',5:'⁵',6:'⁶',7:'⁷',8:'⁸',9:'⁹'};
const FLIP={a:'ɐ',b:'q',c:'ɔ',d:'p',e:'ǝ',f:'ɟ',g:'ƃ',h:'ɥ',i:'ᴉ',j:'ɾ',k:'ʞ',l:'l',m:'ɯ',n:'u',o:'o',p:'d',q:'b',r:'ɹ',s:'s',t:'ʇ',u:'n',v:'ʌ',w:'ʍ',x:'x',y:'ʎ',z:'z',A:'∀',B:'𐐒',C:'Ɔ',D:'ᗡ',E:'Ǝ',F:'Ⅎ',G:'⅁',H:'H',I:'I',J:'ſ',K:'⋊',L:'˥',M:'W',N:'N',O:'O',P:'Ԁ',Q:'Ό',R:'ᴚ',S:'S',T:'⊥',U:'∩',V:'Λ',W:'M',X:'X',Y:'⅄',Z:'Z',1:'Ɩ',2:'ᄅ',3:'Ɛ',4:'ᔭ',5:'ϛ',6:'9',7:'ㄥ',8:'8',9:'6',0:'0','?':'¿','!':'¡','.':'˙',',':"'"};
const ZAL=['\\u0300','\\u0301','\\u0302','\\u0303','\\u0304','\\u0306','\\u0307','\\u0308','\\u030a','\\u0334','\\u0335','\\u0336','\\u034f','\\u0357'];
const STYLES=[['Bold',R(0x1D400,0x1D41A,0x1D7CE)],['Italic',R(0x1D434,0x1D44E,0,EX.Italic)],['Bold Italic',R(0x1D468,0x1D482)],['Script',R(0x1D49C,0x1D4B6,0,EX.Script)],['Cursive Script',R(0x1D4D0,0x1D4EA)],['Fraktur',R(0x1D504,0x1D51E,0,EX.Fraktur)],['Bold Fraktur',R(0x1D56C,0x1D586)],['Double Struck',R(0x1D538,0x1D552,0x1D7D8,EX.Double)],['Sans Serif',R(0x1D5A0,0x1D5BA,0x1D7E2)],['Sans Bold',R(0x1D5D4,0x1D5EE,0x1D7EC)],['Sans Italic',R(0x1D608,0x1D622)],['Sans Bold Italic',R(0x1D63C,0x1D656)],['Typewriter / Monospace',R(0x1D670,0x1D68A,0x1D7F6)],['Bubble / Circled',t=>[...t].map(c=>{const n=c.codePointAt(0);if(n>=65&&n<=90)return String.fromCodePoint(0x24B6+n-65);if(n>=97&&n<=122)return String.fromCodePoint(0x24D0+n-97);if(n>=49&&n<=57)return String.fromCodePoint(0x2460+n-49);if(c=='0')return '⓪';return c}).join('')],['Negative Circled',R(0x1F150,0x1F150)],['Squared',R(0x1F130,0x1F130)],['Negative Squared',R(0x1F170,0x1F170)],['Fullwidth',R(0xFF21,0xFF41,0xFF10)],['Small Caps',M(SC)],['Superscript',M(SUP)],['Strikethrough',C('\\u0336')],['Underline',C('\\u0332')],['Wavy Underline',C('\\u0334')],['Slash Through',C('\\u0338')],['Upside Down',t=>[...t].reverse().map(c=>FLIP[c]||c).join('')],['Zalgo / Glitch',t=>[...t].map((c,i)=>c==' '?c:c+ZAL[i%ZAL.length]+ZAL[(i+5)%ZAL.length]+ZAL[(i+9)%ZAL.length]).join('')]];
const inp=document.getElementById('txt'),box=document.getElementById('results');
let styles=[...STYLES];const p=document.body.dataset.primary;styles.sort((a,b)=>(b[0]==p)-(a[0]==p));
function render(){const t=inp.value||'Bold Text';document.getElementById('count').textContent=t.length+' chars · '+styles.length+' styles';box.innerHTML='';styles.forEach(([name,fn])=>{const out=fn(t);const d=document.createElement('div');d.className='card';const left=document.createElement('div');const s=document.createElement('small');s.textContent=name;const o=document.createElement('div');o.className='out';o.textContent=out;left.append(s,o);const b=document.createElement('button');b.type='button';b.textContent=document.body.dataset.copy||'Copy';b.onclick=async()=>{try{await navigator.clipboard.writeText(out)}catch(e){const ta=document.createElement('textarea');ta.value=out;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove()}b.textContent=document.body.dataset.copied||'Copied!';setTimeout(()=>b.textContent=document.body.dataset.copy||'Copy',1400)};d.append(left,b);box.appendChild(d)})}
inp.addEventListener('input',render);document.getElementById('clear').onclick=()=>{inp.value='';render();inp.focus()};render();'''
def write(rel,content):
 f=os.path.join(OUT,rel);os.makedirs(os.path.dirname(f) or OUT,exist_ok=True);open(f,'w',encoding='utf-8').write(content)
urls=[]
for lang in L:
 for i,t in enumerate(TOOLS):
  write(path(lang,t[0])+'index.html',tool_page(lang,i));urls.append(url(lang,t[0]))
 for slug,name in INFO:
  write(path(lang,slug)+'index.html',info_page(lang,slug,name));urls.append(url(lang,slug))
write('style.css',CSS);write('app.js',JS)
write('404.html','<!DOCTYPE html><html><head><meta charset="utf-8"><title>404 | Bold Text Generator</title><meta name="robots" content="noindex"></head><body><h1>404 – Page not found</h1><p><a href="'+BASE+'/">Bold Text Generator</a></p></body></html>')
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for u in urls: sm+='<url><loc>'+u+'</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>\n'
sm+='</urlset>'
write('sitemap.xml',sm)
write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
write('google23948f65908bc3e6.html','google-site-verification: google23948f65908bc3e6.html');print('pages',len(urls))

# Google Analytics gtag injection
import pathlib as _pl, re as _re
_GA = '<!-- Google tag (gtag.js) --><script async src="https://www.googletagmanager.com/gtag/js?id=G-EQZFM4MF0B"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag(\'js\',new Date());gtag(\'config\',\'G-EQZFM4MF0B\');</script>'
for _p in _pl.Path('_site').rglob('*.html'):
    _c = _p.read_text(errors='ignore')
    if 'G-EQZFM4MF0B' not in _c:
        _n = _re.sub(r'(<head[^>]*>)', lambda m: m.group(1) + '\n' + _GA, _c, count=1, flags=_re.I)
        if _n != _c:
            _p.write_text(_n)
