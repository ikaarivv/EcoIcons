#!/usr/bin/env python3
"""Genera appfilter.xml y drawable.xml. Si existe components.txt (volcado de
'cmd package query-activities --brief ...') usa las actividades exactas."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = f"{ROOT}/app/src/main/res/xml"; AST = f"{ROOT}/app/src/main/assets"

# drawable -> [(paquete, [actividades conocidas])]   (None = adivinar)
K = {
 "smartlauncher":[("ginlemon.flowerfree",None)],
 "clima":[("com.google.android.apps.weather",None)],
 "grabador":[("com.kimcy929.screenrecorder",None)],
 "telegram":[("org.telegram.messenger",["org.telegram.messenger.DefaultIcon"])],
 "materialyou":[("com.appslab.materialyou.widgetspro",None)],
 "letterboxd":[("com.letterboxd.letterboxd",None)],
 "mercadopago":[("com.mercadopago.wallet",None)],
 "freefire":[("com.dts.freefireth",["com.dts.freefireth.FFMainActivity"])],
 "roblox":[("com.roblox.client",["com.roblox.client.startup.ActivitySplash"])],
 "whatsapp":[("com.whatsapp",["com.whatsapp.Main"])],
 "discord":[("com.discord",["com.discord.app.AppActivity$Main"])],
 "chatgpt":[("com.openai.chatgpt",["com.openai.chatgpt.MainActivity"])],
 "sube":[("com.sube.app",None)],
 "archivetune":[("moe.rukamori.archivetune",None)],
 "shizuku":[("moe.shizuku.privileged.api",["moe.shizuku.manager.MainActivity"])],
 "sdmaid":[("eu.darken.sdmse",["eu.darken.sdmse.main.ui.MainActivity"])],
 "mipersonal":[("ar.com.personal",None)],
 "reddit":[("com.reddit.frontpage",["com.reddit.frontpage.StartActivity"])],
 "brave":[("com.brave.browser",["com.google.android.apps.chrome.Main"])],
 "uala":[("ar.com.bancar.uala",None)],
 "instagram":[("com.instagram.android",["com.instagram.mainactivity.MainActivity","com.instagram.mainactivity.LauncherActivity"])],
 "pix":[("com.pashapuma.pix.material.you.iconpack",None)],
 "localsend":[("org.localsend.localsend_app",["org.localsend.localsend_app.MainActivity"])],
 "reloj":[("com.google.android.deskclock",["com.android.deskclock.DeskClock"])],
 "pinterest":[("com.pinterest",["com.pinterest.activity.PinterestActivity"])],
 "telefono":[("com.google.android.dialer",["com.google.android.dialer.extensions.GoogleDialtactsActivity"])],
 "youtube":[("app.morphe.android.youtube",["com.google.android.youtube.app.honeycomb.Shell$HomeActivity"]),("com.google.android.youtube",["com.google.android.youtube.app.honeycomb.Shell$HomeActivity"])],
 "x":[("com.twitter.android",["com.twitter.android.StartActivity","com.twitter.app.main.MainActivity"])],
 "opencamera":[("net.sourceforge.opencamera",["net.sourceforge.opencamera.MainActivity"])],
 "drive":[("com.google.android.apps.docs",["com.google.android.apps.docs.app.NewMainProxyActivity"])],
 "word":[("com.microsoft.office.word",["com.microsoft.office.apphost.LaunchActivity"])],
 "untitled":[("stream.untitled",None)],
 "rappi":[("com.grability.rappi",None)],
 "contactos":[("com.google.android.contacts",["com.android.contacts.activities.PeopleActivity"])],
 "yokan":[("app.yokan",None)],
 "minecraft":[("com.mojang.minecraftpe",["com.mojang.minecraftpe.MainActivity"])],
 "galeria":[("com.kaii.photos",None)],
 "hail":[("com.aistra.hail",["com.aistra.hail.ui.main.MainActivity"])],
 "tiktok":[("com.zhiliaoapp.musically",["com.ss.android.ugc.aweme.splash.SplashActivity"])],
 "googlefotos":[("com.google.android.apps.photos",["com.google.android.apps.photos.home.HomeActivity"])],
 "calendario":[("com.google.android.calendar",["com.android.calendar.AllInOneActivity"])],
 "artists":[("com.spotify.s4a",None)],
 "bitwarden":[("com.x8bit.bitwarden",["com.x8bit.bitwarden.MainActivity"])],
 "mercadolibre":[("com.mercadolibre",["com.mercadolibre.splash.SplashActivity"])],
 "nuvio":[("com.nuvio.app",None)],
 "facebook":[("com.facebook.katana",["com.facebook.katana.LoginActivity"])],
 "didi":[("com.didiglobal.passenger",None)],
 "adm":[("com.dv.adm",["com.dv.adm.AEditor"])],
 "familylink":[("com.google.android.apps.kids.familylink",None)],
 "messenger":[("com.facebook.orca",["com.facebook.messenger.neue.MainActivity"])],
 "miargentina":[("ar.gob.argentinagobar",None)],
 "sealplus":[("com.maheshtechnicals.sealplus",None)],
 "solidexplorer":[("pl.solidexplorer2",["pl.solidexplorer.SolidExplorer"])],
 "claude":[("com.anthropic.claude",["com.anthropic.claude.MainActivity"])],
 "youcut":[("com.camerasideas.trimmer",None)],
 "soundcloud":[("com.soundcloud.android",["com.soundcloud.android.launcher.LauncherActivity"])],
 "keep":[("com.google.android.keep",["com.google.android.keep.activities.BrowseActivity"])],
 "calculadora":[("com.marktka.calculatorYou",None)],
 "amuse":[("io.amuse.android",None)],
 "installerx":[("com.rosan.installer.x.revived",None)],
 "gboard":[("com.google.android.inputmethod.latin",["com.android.inputmethod.latin.setup.SetupActivity"])],
 "morphe":[("app.morphe.manager",None)],
 # Apps de Google/Microsoft de tu PDF que no estaban en la lista
 "google":[("com.google.android.googlequicksearchbox",["com.google.android.googlequicksearchbox.SearchActivity"])],
 "maps":[("com.google.android.apps.maps",["com.google.android.maps.MapsActivity"])],
 "playstore":[("com.android.vending",["com.android.vending.AssetBrowserActivity"])],
 "onedrive":[("com.microsoft.skydrive",["com.microsoft.skydrive.MainActivity"])],
 "gemini":[("com.google.android.apps.bard",["com.google.android.apps.bard.shellapp.BardEntryPointActivity"])],
 "mensajes":[("com.google.android.apps.messaging",["com.google.android.apps.messaging.ui.ConversationListActivity"])],
}
GUESS = ["{p}.MainActivity","{p}.ui.MainActivity","{p}.activity.MainActivity","{p}.ui.main.MainActivity","{p}.main.MainActivity"]

# volcado real (opcional)
real = {}
cf = f"{ROOT}/components.txt"
if os.path.exists(cf):
    for line in open(cf, encoding="utf-8", errors="ignore"):
        m = re.search(r"([A-Za-z0-9_.]+)/(\.?[A-Za-z0-9_.$]+)", line)
        if m:
            p, a = m.groups()
            if a.startswith("."): a = p + a
            real.setdefault(p, []).append(a)

def esc(t): return t.replace("&","&amp;").replace("$","$")
items, seen = [], set()
for dr, lst in K.items():
    if not os.path.exists(f"{ROOT}/app/src/main/res/drawable-nodpi/{dr}.png"):
        print("falta PNG:", dr); continue
    for p, acts in lst:
        cand = real.get(p) or acts or [g.format(p=p) for g in GUESS]
        for a in cand:
            key = (p, a)
            if key in seen: continue
            seen.add(key)
            items.append(f'    <item component="ComponentInfo{{{p}/{a}}}" drawable="{dr}"/>')
xml = '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <iconback img1="iconback"/>\n' if False else '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
xml += "\n".join(items) + "\n</resources>\n"
os.makedirs(RES, exist_ok=True); os.makedirs(AST, exist_ok=True)
open(f"{RES}/appfilter.xml","w",encoding="utf-8").write(xml)
open(f"{AST}/appfilter.xml","w",encoding="utf-8").write(xml)
dx = '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <version>1</version>\n    <category title="Todos"/>\n'
dx += "\n".join(f'    <item drawable="{d}"/>' for d in sorted(K) if os.path.exists(f"{ROOT}/app/src/main/res/drawable-nodpi/{d}.png")) + "\n</resources>\n"
open(f"{RES}/drawable.xml","w",encoding="utf-8").write(dx)
print(len(items), "entradas en appfilter;", "con volcado real" if real else "con actividades conocidas/estimadas")
