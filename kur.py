#!/usr/bin/env python3
"""samimipatates_STUDIO sitesini kurar. Gizlilik ve destek sayfaları metin/ klasöründeki yazılardan gelir.
Bir yazıyı değiştirince çalıştır: python3 kur.py"""
import html, pathlib, re

kok = pathlib.Path(__file__).resolve().parent
(kok / ".nojekyll").write_text("")

(kok / "dosya/stil.css").write_text("""@font-face{font-family:Baslik;src:url(DefterBaslik.ttf);font-display:swap}
:root{--zemin:#F7F3EC;--kagit:#fff;--murekkep:#2A2530;--yumusak:#655D6E;--mor:#73568A;--cizgi:#E3DBE8;color-scheme:light dark}
@media(prefers-color-scheme:dark){:root{--zemin:#24202E;--kagit:#302B3C;--murekkep:#F3EFF7;--yumusak:#BDB3C9;--mor:#CDB4DF;--cizgi:#453E54}}
*{box-sizing:border-box}
body{margin:0;background:var(--zemin);color:var(--murekkep);font:17px/1.6 system-ui,-apple-system,sans-serif}
main,header,footer{max-width:720px;margin:0 auto;padding:0 22px}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;padding-top:18px}
header img{display:block;width:210px;height:auto;image-rendering:pixelated}
a{color:var(--mor);text-underline-offset:3px}
h1,h2,h3{font-family:Baslik,system-ui,sans-serif;line-height:1.2;text-wrap:balance}
h1{font-size:clamp(30px,7vw,42px);margin:34px 0 12px}
h2{font-size:25px;margin:44px 0 10px}
h3{font-size:20px;margin:28px 0 4px}
p{margin:0 0 14px}
ul{padding-left:20px}li{margin:6px 0}
.uygulama{margin:0 0 16px;display:grid;grid-template-columns:92px 1fr;gap:18px;background:var(--kagit);border-radius:20px;padding:20px}
.uygulama img{width:92px;height:92px;border-radius:21px}
.uygulama h3{margin:0}.uygulama p{margin:4px 0 10px}
.baglanti{display:flex;flex-wrap:wrap;gap:6px 20px}
.baglanti a,header nav a{display:inline-block;padding:8px 0}
.yatay{display:block;width:100%;height:auto;margin-top:26px;border-radius:20px;image-rendering:pixelated}
footer{margin-top:54px;padding-top:18px;padding-bottom:40px;border-top:1px solid var(--cizgi);color:var(--yumusak);font-size:15px}
""", encoding="utf-8")

POSTA = "tostos.studio@gmail.com"
# Sıra, ana sayfadaki sıradır. Klasör adları mağazaya yazılan adreslerdir, yayından sonra değişmesin.
UYGULAMA = [
 dict(ad="kedakika", tr=("kedakika", "Kedakika", "Tostop'a bir iş ver, süreyi karnında tutsun, bitince kâğıdı masadan itsin. Odak sayacı, yapılacaklar ve notlar."),
      en=("kedakika", "Kedakika", "Give Tostop the cat a task: he keeps the time on his belly and pushes the paper off the desk when it is done. A focus timer, tasks and notes.")),
 dict(ad="eskidikce", tr=("eskidikce", "Eskidikçe: Eşya Defteri", "Yıllardır yanında olan eşyaların defteri. Anıları, izleri ve tamirleri yaz. Çatlakları altınla doldur, kusurun güzelliğini keşfet."),
      en=("keepworn", "Keepworn: Object Journal", "A notebook for the things that have been with you for years. Keep their memories, marks and repairs. Fill the cracks with gold and discover the beauty of imperfection.")),
 dict(ad="yap-gel", tr=("yap-gel", "Yap Gel: Aile Defteri", "Diğerleri görevleri takip eder. Yap Gel, çocukluğundan bir yıl saklar. Çocuğunuzla birlikte tuttuğunuz telli bir defter."),
      en=("yapgel", "Yapgel: Our Family Notebook", "Others track chores. This one keeps a year of childhood. A spiral notebook you keep together with your child.")),
 dict(ad="sevgice", tr=("sevgice", "Sevgice: Küçük İncelikler", "Sevdiğine her gün küçük bir jest. Puan yok, seri yok, yalnızca sevgi var."),
      en=("sevgice", "Sevgice: Small Acts of Love", "One small gesture a day for someone you love. No points, no streaks, just love.")),
]
SAYFA = {"gizlilik": dict(tr="gizlilik", en="privacy"), "destek": dict(tr="destek", en="support")}

M = {
 "tr": dict(ev="", oteki="en/", dil="English",
  tanim="iPhone ve Apple Watch için yalın ve zarif uygulamalar.", h1="Yalın ve Zarif Uygulamalar",
  biz=["samimipatates_STUDIO, iPhone ve Apple Watch için yalın ve zarif uygulamalar ile hikâyeli oyunlar yapan bağımsız bir stüdyodur. Uygulamalar Türkiye'de, gündelik hayattan çıkar; kodları yapay zekâ desteğiyle yazılır.",
       "Hepsi aynı şeyi ister: telefona bakılan süre değil, telefonun dışında yaşanan an değerli olsun."],
  uy="Uygulamalar",
  durum="iPhone için hazırlanıyor.",
  ilke="İlkelerimiz", ilkeler=[("Veri toplamıyoruz.","Hesap, takip ve analiz yok."),("Suçlamıyoruz.","Uygulamalar size hizmet etsin, siz onlara değil."),("Yazdıklarınız sizindir.","Ödeme yapmasanız da yazdıklarınıza ulaşın, dilediğinizi dışa aktarın."),("Abonelik yok.","Dilerseniz tek seferlik ödeme var."),("Otomatik gece modu:","Gözleriniz bayram etsin.")],
  yaz="Merak ettikleriniz ve daha fazlası için:", g="Gizlilik", d="Destek", ana="Ana sayfa", yok="Bu sayfa burada değil",
  dip="Bu sitede çerez, form ve ziyaretçi ölçümü yoktur. Site GitHub Pages'te durur; GitHub güvenlik için ziyaretçilerin IP adreslerini kaydedebilir."),
 "en": dict(ev="en/", oteki="", dil="Türkçe",
  tanim="Simple, elegant apps for iPhone and Apple Watch.", h1="Simple, Elegant Apps",
  biz=["samimipatates_STUDIO is an independent studio making simple, elegant apps and story games for iPhone and Apple Watch. The apps are made in Türkiye and come from everyday life; their code is written with the help of AI.",
       "They all want the same thing: for the moments away from the phone to matter more than the minutes spent on it."],
  uy="Apps",
  durum="Coming to iPhone.",
  ilke="What we stand by", ilkeler=[("We collect no data.","No accounts, tracking or analytics."),("We don’t do guilt.","The apps should serve you, not the other way round."),("What you write is yours.","Read it and export whatever you like, even if you never pay."),("No subscriptions.","Just a one-time payment, if you want it."),("Automatic dark mode:","A treat for your eyes.")],
  yaz="For your questions and more:", g="Privacy", d="Support", ana="Home", yok="This page is not here",
  dip="This site has no cookies, forms or visitor analytics. It is hosted on GitHub Pages; GitHub may log visitors’ IP addresses for security."),
}

def sayfa(yol, dil, baslik, govde, oteki, tanim, on=None):
    m = M[dil]
    k = on if on is not None else "../" * yol.count("/")
    hedef = kok / yol / "index.html" if not yol.endswith(".html") else kok / yol
    hedef.parent.mkdir(parents=True, exist_ok=True)
    b = lambda y: (k + y) or "./"
    hedef.write_text(f"""<!doctype html>
<html lang="{dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(baslik)}</title>
<meta name="description" content="{html.escape(tanim)}">
<link rel="icon" href="{k}dosya/patates.png">
<link rel="stylesheet" href="{k}dosya/stil.css">
</head>
<body>
<header>
<a href="{b(m['ev'])}"><picture><source srcset="{k}dosya/logo-koyu.png" media="(prefers-color-scheme: dark)"><img src="{k}dosya/logo-acik.png" width="792" height="264" alt="samimipatates_STUDIO"></picture></a>
<nav><a href="{b(oteki)}" lang="{'en' if dil == 'tr' else 'tr'}">{m['dil']}</a></nav>
</header>
<main>
{govde}
</main>
<footer>
<p>samimipatates_STUDIO · <a href="mailto:{POSTA}">{POSTA}</a></p>
<p>{m['dip']}</p>
<picture><source srcset="{k}dosya/yatay-koyu.png" media="(prefers-color-scheme: dark)"><img class="yatay" src="{k}dosya/yatay-acik.png" width="1440" height="360" alt="" loading="lazy"></picture>
</footer>
</body>
</html>
""", encoding="utf-8")

def md(metin):
    """Yalnızca metin/ dosyalarında geçen başlık, kalın ve paragrafları çevirir."""
    out = []
    for p in re.split(r"\n\s*\n", metin.strip()):
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(p.strip(), quote=False)).replace(POSTA, f'<a href="mailto:{POSTA}">{POSTA}</a>')
        if t.startswith("# "): out.append(f"<h1>{t[2:]}</h1>")
        elif t.startswith("## "): out.append(f"<h3>{t[3:]}</h3>")
        else: out.append(f"<p>{t}</p>")
    return "\n".join(out).replace("<h3>", "<h2>").replace("</h3>", "</h2>")

def adres(u, dil, tur): return f"{M[dil]['ev']}{u[dil][0]}/{SAYFA[tur][dil]}/"

for dil, m in M.items():
    k, oteki = "../" * m["ev"].count("/"), "en" if dil == "tr" else "tr"
    kartlar = "\n".join(f"""<div class="uygulama"><img src="{k}dosya/{u['ad']}.png" width="92" height="92" alt=""><div>
<h3>{u[dil][1]}</h3><p>{u[dil][2]} {m['durum']}</p>
<div class="baglanti"><a href="{k}{adres(u, dil, 'gizlilik')}">{m['g']}</a><a href="{k}{adres(u, dil, 'destek')}">{m['d']}</a></div></div></div>""" for u in UYGULAMA)
    govde = f"<h1>{m['h1']}</h1>\n" + "\n".join(f"<p>{x}</p>" for x in m["biz"]) + f"""
<h2>{m['uy']}</h2>
{kartlar}
<h2>{m['ilke']}</h2>
<ul>""" + "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in m["ilkeler"]) + f"""</ul>
<h2>{m['yaz']}</h2>
<p><a href="mailto:{POSTA}">{POSTA}</a></p>"""
    sayfa(m["ev"], dil, "samimipatates_STUDIO", govde, m["oteki"], m["tanim"])
    for u in UYGULAMA:
        for tur in SAYFA:
            ad = f"{u[dil][1].split(': ')[0]}: {m['g' if tur == 'gizlilik' else 'd']}"
            sayfa(adres(u, dil, tur), dil, ad, md((kok / f"metin/{u['ad']}-{tur}-{dil}.md").read_text(encoding="utf-8")), adres(u, oteki, tur), ad)
t = M["tr"]
sayfa("404.html", "tr", "samimipatates_STUDIO", f"<h1>{t['yok']}</h1><p>{M['en']['yok']}.</p><p><a href='/samimipatates-studio/'>{t['ana']} / {M['en']['ana']}</a></p>", "en/", t["tanim"], on="/samimipatates-studio/")
print("kuruldu")
