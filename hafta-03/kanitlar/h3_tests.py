import json,sys,datetime
from playwright.sync_api import sync_playwright
APP=sys.argv[1]; OUT=sys.argv[2]
res=[]
def totals(p):
    p.click("#role-reception")
    t="/".join(p.inner_text("#metric-"+k) for k in ["pending","completed","cancelled","total"])
    return t
def st(p,id):
    return p.inner_text(f'#appointments article[data-appointment-id="{id}"] .status-pill')
def slot(p,t):
    return p.inner_text(f'#slots button[data-time="{t}"] small')
with sync_playwright() as pw:
    b=pw.chromium.launch(); ver=b.version
    def fresh():
        ctx=b.new_context(viewport={"width":1280,"height":900}); p=ctx.new_page()
        p.dlg=[]; p.mode={"a":True}
        p.on("dialog", lambda d:(p.dlg.append(d.message), d.accept() if p.mode["a"] else d.dismiss()))
        p.goto("file://"+APP); p.click("#reset-data"); p.dlg.clear(); return ctx,p
    def rec(tid,ac,start,steps,exp,got,ok,shot):
        res.append(dict(test=tid,kabul=ac,baslangic=start,islem=steps,beklenen=exp,gercek=got,durum="Geçti" if ok else "Kaldı",kanit=shot))
    # T01
    ctx,p=fresh(); txt=p.inner_text("#cancel-rules")
    need=["size ait","Bekliyor","Tamamlandı","İptal edildi","silinmez","başka etkin randevu yoksa","Tamam","vazgeçer"]
    miss=[w for w in need if w not in txt]
    p.screenshot(path=OUT+"/H3-T01-aciklama.png"); rec("T01","H3-AC01, H3-AC02","Hasta / Ece / Deniz Arı / 12.11.2030, veri sıfırlandı","Ana açıklama okundu (pencere açılmadan)","Kendi+Bekliyor koşulu, Tamamlandı/İptal edildi yasağı, kaydın silinmemesi, koşullu saat, Tamam/İptal anlamı görünür","Eksik ifade: "+(", ".join(miss) or "yok"),not miss,"H3-T01-aciklama.png"); ctx.close()
    # T02 vazgeç
    ctx,p=fresh(); before=totals(p); p.click("#role-patient")
    p.mode["a"]=False; p.click('button[data-action="cancel"][data-id="R001"]')
    n=p.inner_text("#notice-text"); s1=st(p,"R001"); sl=slot(p,"09:00"); dlg=p.dlg[-1]; p.screenshot(path=OUT+"/H3-T02-vazgec.png"); after=totals(p)
    ok= s1=="Bekliyor" and sl=="Dolu" and "iptal edilmedi" in n and before==after
    rec("T02","H3-AC04 (a), ALT-01","Hasta / Ece / Deniz Arı; R001 09:00 Bekliyor; toplamlar "+before,"İptal et → pencerede İptal","R001 Bekliyor, 09:00 Dolu, 'iptal edilmedi' mesajı, toplamlar değişmez",f"R001 {s1}, 09:00 {sl}; mesaj: \"{n}\"; toplamlar {before} → {after}",ok,"H3-T02-vazgec.png"); ctx.close()
    # T03 onaylı iptal
    ctx,p=fresh(); before=totals(p); p.click("#role-patient")
    p.click('button[data-action="cancel"][data-id="R001"]'); dlg=p.dlg[-1]
    s1=st(p,"R001"); sl=slot(p,"09:00"); n=p.inner_text("#notice-text"); p.screenshot(path=OUT+"/H3-T03-onayli-iptal.png"); after=totals(p)
    okd=all(w in dlg for w in ["R001","Ece Yılmaz","09:00","Tamam:","İptal:"])
    ok= s1=="İptal edildi" and sl=="Uygun" and okd and before.split("/")[3]==after.split("/")[3]
    rec("T03","H3-AC03, H3-AC04 (b), AC-03","Aynı başlangıç (ayrı, taze veri); toplamlar "+before,"İptal et → pencerede Tamam","Pencerede kimlik/hasta/saat ve Tamam/İptal anlamı; R001 İptal edildi listede; 09:00 Uygun; toplam kayıt değişmez",f"Pencere: \"{dlg}\"; R001 {s1}, 09:00 {sl}; toplamlar {before} → {after}",ok,"H3-T03-onayli-iptal.png"); ctx.close()
    # T04 Tamamlandı
    ctx,p=fresh(); p.click("#role-patient")
    has=p.locator('button[data-action="cancel"][data-id="R003"]').count(); s3=st(p,"R003"); sl=slot(p,"11:00"); txt=p.inner_text("#cancel-rules")
    p.screenshot(path=OUT+"/H3-T04-tamamlandi.png")
    ok= has==0 and s3=="Tamamlandı" and sl=="Kapalı" and "Tamamlandı" in txt
    rec("T04","H3-AC05","Hasta / Ece / Deniz Arı; R003 11:00 Tamamlandı","R003 satırı, 11:00 ve açıklama incelendi","R003'te İptal et yok; 11:00 Kapalı; açıklamada Tamamlandı yasağı",f"R003 {s3}, iptal düğmesi sayısı {has}; 11:00 {sl}",ok,"H3-T04-tamamlandi.png"); ctx.close()
    # T05 hasta filtresi
    ctx,p=fresh(); p.click("#role-patient"); p.select_option("#patient-select","kaan")
    ids=p.eval_on_selector_all("#appointments article","e=>e.map(x=>x.dataset.appointmentId)"); p.screenshot(path=OUT+"/H3-T05-hasta-filtresi.png")
    ok= ids==["R002","R004"]
    rec("T05","H3-AC06, FR-03","Hasta / Kaan / Deniz Arı / 12.11.2030","Hasta Kaan seçildi","Yalnız Kaan'ın R002 ve R004 kayıtları; Ece'nin kayıtları yok",f"Listelenen: {', '.join(ids)}",ok,"H3-T05-hasta-filtresi.png"); ctx.close()
    # T06 sayılar zinciri
    ctx,p=fresh(); t0=totals(p); p.click("#role-patient")
    p.click('#slots button[data-time="09:30"]'); p.click("#book-appointment"); new=p.inner_text("#notice-text").split(" ")[0]
    t1=totals(p); p.click("#role-patient"); p.mode["a"]=False; p.click(f'button[data-action="cancel"][data-id="{new}"]'); t2=totals(p)
    p.click("#role-patient"); p.mode["a"]=True; p.click(f'button[data-action="cancel"][data-id="{new}"]'); t3=totals(p); p.screenshot(path=OUT+"/H3-T06-sayilar.png")
    ok= (t0,t1,t2,t3)==("2/1/1/4","3/1/1/5","3/1/1/5","2/1/2/5")
    rec("T06","H3-AC04, FR-06","Ece / Deniz Arı / 12.11.2030, taze veri; 09:30 Uygun",f"{new} oluşturuldu → vazgeçildi → iptal onaylandı; her adımdan sonra Resepsiyon toplamları","2/1/1/4 → 3/1/1/5 → 3/1/1/5 → 2/1/2/5",f"{t0} → {t1} → {t2} → {t3}",ok,"H3-T06-sayilar.png"); ctx.close()
    b.close()
meta=dict(tarih=datetime.datetime.now().strftime("%d.%m.%Y %H:%M"),tarayici="Chromium "+ver+" (Playwright, headless)",sonuclar=res)
json.dump(meta,open(OUT+"/h3-test-sonuclari.json","w"),ensure_ascii=False,indent=1)
for r in res: print(r["test"],r["durum"],"|",r["gercek"][:150])
