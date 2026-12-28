#!/usr/bin/env python3
"""Generate /privacy/index.html, the privacy policy, in English and German.

Navigation, footer and shared scripts come from the case-study generator and the page head from the
blog generator, so the page stays in sync with the rest of the site. Both languages are in the page;
the site's language toggle (which sets <html lang>) shows one of them.

Update the policy whenever the site starts or stops using a service, and bump UPDATED.

Usage:
  python3 tools/privacy/build.py          write the page
  python3 tools/privacy/build.py --check  exit 1 if it would change (no writes)
"""
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'privacy', 'index.html')
UPDATED_EN = '28 December 2026'
UPDATED_DE = '28. Dezember 2026'
EMAIL = 'hello@abdulhabeeb.com'

spec = importlib.util.spec_from_file_location('blog_build', os.path.join(ROOT, 'tools', 'blog', 'build.py'))
bl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bl)
cs = bl.cs

UI_DE = {'pv_label': 'Datenschutz'}

M = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

EN = f'''
<h1>Privacy policy</h1>
<p class="pv-updated">Last updated: {UPDATED_EN}</p>

<h2>The short version</h2>
<ul>
  <li>This site sets no cookies unless you allow Google Analytics on the home page.</li>
  <li>Visits are counted with Umami, which runs on my own server, uses no cookies and does not store your IP address.</li>
  <li>If you use the AI chat, your question is sent to Anthropic to write the answer.</li>
  <li>Fonts are loaded from Google, and some icons from jsDelivr.</li>
</ul>

<h2>Who is responsible</h2>
<p>Abdul Habeeb, Saarbrücken, Germany. Email: {M}</p>

<h2>Hosting</h2>
<p>This site is delivered by Cloudflare Pages (Cloudflare, Inc., USA). When you open a page, Cloudflare processes your IP address, browser details, the page requested and the time, to deliver the site and protect it against attacks. The legal basis is my legitimate interest in running a secure website (Art. 6(1)(f) GDPR). Cloudflare is certified under the EU-US Data Privacy Framework. <a href="https://www.cloudflare.com/privacypolicy/" target="_blank" rel="noopener">Cloudflare's privacy policy</a></p>

<h2>Visitor statistics (Umami)</h2>
<p>I count visits with Umami, an open-source analytics tool that I run on a server rented from Hetzner Online GmbH in Finland (EU). Requests to it pass through Cloudflare.</p>
<p>Umami records the page you view, the page you came from, your browser, operating system, device type, screen size and language, and your country, region and city, worked out from your IP address. Your IP address itself is not stored. To count unique visitors, Umami stores a one-way code calculated from your IP address, your browser details and a value that changes every month. It cannot be turned back into your IP address, and it lets me see that two visits in the same month came from the same browser, not who you are.</p>
<p>Umami sets no cookies and stores nothing on your device. The data stays on my server and is not shared. The legal basis is my legitimate interest in understanding how the site is used (Art. 6(1)(f) GDPR).</p>

<h2>Google Analytics, only with your consent</h2>
<p>The home page asks whether I may use Google Analytics. Nothing from Google Analytics loads unless you click "Allow".</p>
<p>If you allow it, the site loads Google Analytics 4 and Google Tag Manager from Google Ireland Limited. They set cookies (such as <code>_ga</code>) that recognise your browser on later visits, and collect how you use the site. Advertising features are turned off. Data may be transferred to Google LLC in the USA, which is certified under the EU-US Data Privacy Framework. The legal basis is your consent (Art. 6(1)(a) GDPR and § 25(1) TDDDG).</p>
<p>You can withdraw your consent at any time with "Privacy settings" in the footer of the home page. Your choice is saved in your browser. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google's privacy policy</a></p>

<h2>Fonts and icons</h2>
<p>The fonts DM Sans and Instrument Serif are loaded from Google Fonts (Google Ireland Limited), and the technology icons on the home page from the jsDelivr network. To deliver them, your browser connects to their servers, which receive your IP address. The legal basis is my legitimate interest in showing the site consistently (Art. 6(1)(f) GDPR).</p>

<h2>AI chat and case-study summaries</h2>
<p>The chat on the home page and the summaries and questions on case-study pages use Claude, an AI model by Anthropic PBC (USA). Using them is optional. When you ask something, your question and the last few messages of the conversation are sent, through Cloudflare, to Anthropic to write the answer. <a href="https://www.anthropic.com/legal/privacy" target="_blank" rel="noopener">Anthropic's privacy policy</a></p>
<p>On my side, questions and answers are kept for 30 days, without your IP address, so I can see what visitors ask. To limit each visitor to a few questions a day, a one-way code of your IP address, made with a secret value, is kept for up to 48 hours. Please don't enter personal information in the chat. The legal basis is my legitimate interest in offering and protecting the chat (Art. 6(1)(f) GDPR).</p>

<h2>Stored in your browser</h2>
<p>The site saves a few settings in your browser's storage: your theme (light or dark), your language, your Google Analytics choice, and whether the chat greeting has been shown. They are not sent to me and are needed for the features you use (§ 25(2) no. 2 TDDDG). You can delete them in your browser settings.</p>

<h2>Email</h2>
<p>If you email me, I use your address and message to reply, and keep them as long as the conversation needs (Art. 6(1)(b) or (f) GDPR).</p>

<h2>Links to other sites</h2>
<p>This site links to other sites, such as LinkedIn, GitHub and the projects I built. Their own privacy policies apply once you open them.</p>

<h2>Your rights</h2>
<p>You have the right to access your data (Art. 15 GDPR), to have it corrected (Art. 16) or deleted (Art. 17), to restrict its processing (Art. 18), to receive it in a portable format (Art. 20), and to object to processing based on legitimate interest (Art. 21). You can withdraw consent at any time, with effect for the future (Art. 7(3)). Write to {M}.</p>
<p>You can also complain to a data protection authority, for example the Unabhängiges Datenschutzzentrum Saarland.</p>
<p>Because Umami and the chat logs store no IP addresses, I usually cannot find records that belong to you.</p>

<h2>Changes</h2>
<p>I update this policy when the site changes. The date at the top shows the latest version.</p>
'''

DE = f'''
<h1>Datenschutzerklärung</h1>
<p class="pv-updated">Stand: {UPDATED_DE}</p>

<h2>Das Wichtigste in Kürze</h2>
<ul>
  <li>Diese Website setzt keine Cookies, außer du erlaubst Google Analytics auf der Startseite.</li>
  <li>Besuche zähle ich mit Umami. Es läuft auf meinem eigenen Server, nutzt keine Cookies und speichert deine IP-Adresse nicht.</li>
  <li>Wenn du den KI-Chat nutzt, wird deine Frage an Anthropic geschickt, um die Antwort zu schreiben.</li>
  <li>Schriften werden von Google geladen, einige Icons von jsDelivr.</li>
</ul>

<h2>Verantwortlich</h2>
<p>Abdul Habeeb, Saarbrücken, Deutschland. E-Mail: {M}</p>

<h2>Hosting</h2>
<p>Diese Website wird über Cloudflare Pages (Cloudflare, Inc., USA) ausgeliefert. Wenn du eine Seite aufrufst, verarbeitet Cloudflare deine IP-Adresse, Angaben zu deinem Browser, die aufgerufene Seite und den Zeitpunkt, um die Website auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist mein berechtigtes Interesse an einer sicheren Website (Art. 6 Abs. 1 lit. f DSGVO). Cloudflare ist nach dem EU-US Data Privacy Framework zertifiziert. <a href="https://www.cloudflare.com/de-de/privacypolicy/" target="_blank" rel="noopener">Datenschutzerklärung von Cloudflare</a></p>

<h2>Besucherstatistik (Umami)</h2>
<p>Ich zähle Besuche mit Umami, einem Open-Source-Analysetool, das ich auf einem gemieteten Server der Hetzner Online GmbH in Finnland (EU) betreibe. Anfragen dorthin laufen über Cloudflare.</p>
<p>Umami erfasst die aufgerufene Seite, die Seite, von der du kommst, deinen Browser, dein Betriebssystem, Gerätetyp, Bildschirmgröße und Sprache sowie Land, Region und Stadt, ermittelt aus deiner IP-Adresse. Die IP-Adresse selbst wird nicht gespeichert. Um eindeutige Besucher zu zählen, speichert Umami einen Einweg-Code aus deiner IP-Adresse, deinen Browserangaben und einem Wert, der sich jeden Monat ändert. Er lässt sich nicht in deine IP-Adresse zurückrechnen und zeigt mir nur, dass zwei Besuche im selben Monat vom selben Browser kamen, nicht wer du bist.</p>
<p>Umami setzt keine Cookies und speichert nichts auf deinem Gerät. Die Daten bleiben auf meinem Server und werden nicht weitergegeben. Rechtsgrundlage ist mein berechtigtes Interesse daran, zu verstehen, wie die Website genutzt wird (Art. 6 Abs. 1 lit. f DSGVO).</p>

<h2>Google Analytics, nur mit deiner Einwilligung</h2>
<p>Die Startseite fragt, ob ich Google Analytics verwenden darf. Solange du nicht auf „Erlauben“ klickst, wird nichts von Google Analytics geladen.</p>
<p>Wenn du zustimmst, lädt die Website Google Analytics 4 und den Google Tag Manager von der Google Ireland Limited. Dabei werden Cookies gesetzt (etwa <code>_ga</code>), die deinen Browser bei späteren Besuchen wiedererkennen, und es wird erfasst, wie du die Website nutzt. Werbefunktionen sind ausgeschaltet. Daten können an die Google LLC in den USA übermittelt werden, die nach dem EU-US Data Privacy Framework zertifiziert ist. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO und § 25 Abs. 1 TDDDG).</p>
<p>Du kannst deine Einwilligung jederzeit über „Datenschutzeinstellungen“ in der Fußzeile der Startseite widerrufen. Deine Wahl wird in deinem Browser gespeichert. <a href="https://policies.google.com/privacy?hl=de" target="_blank" rel="noopener">Datenschutzerklärung von Google</a></p>

<h2>Schriften und Icons</h2>
<p>Die Schriften DM Sans und Instrument Serif werden von Google Fonts (Google Ireland Limited) geladen, die Technologie-Icons auf der Startseite über das jsDelivr-Netzwerk. Dafür verbindet sich dein Browser mit deren Servern, die deine IP-Adresse erhalten. Rechtsgrundlage ist mein berechtigtes Interesse an einer einheitlichen Darstellung (Art. 6 Abs. 1 lit. f DSGVO).</p>

<h2>KI-Chat und Zusammenfassungen der Fallstudien</h2>
<p>Der Chat auf der Startseite sowie die Zusammenfassungen und Fragen auf den Fallstudien-Seiten nutzen Claude, ein KI-Modell der Anthropic PBC (USA). Die Nutzung ist freiwillig. Wenn du etwas fragst, werden deine Frage und die letzten Nachrichten des Gesprächs über Cloudflare an Anthropic geschickt, um die Antwort zu schreiben. <a href="https://www.anthropic.com/legal/privacy" target="_blank" rel="noopener">Datenschutzerklärung von Anthropic</a></p>
<p>Bei mir werden Fragen und Antworten 30 Tage lang ohne deine IP-Adresse gespeichert, damit ich sehe, was Besucher fragen. Um jeden Besucher auf wenige Fragen am Tag zu begrenzen, wird ein Einweg-Code deiner IP-Adresse, gebildet mit einem geheimen Wert, bis zu 48 Stunden gespeichert. Bitte gib im Chat keine persönlichen Daten ein. Rechtsgrundlage ist mein berechtigtes Interesse daran, den Chat anzubieten und vor Missbrauch zu schützen (Art. 6 Abs. 1 lit. f DSGVO).</p>

<h2>Im Browser gespeichert</h2>
<p>Die Website speichert ein paar Einstellungen im Speicher deines Browsers: dein Farbschema (hell oder dunkel), deine Sprache, deine Wahl zu Google Analytics und ob die Begrüßung des Chats schon angezeigt wurde. Sie werden nicht an mich gesendet und sind für die Funktionen nötig, die du nutzt (§ 25 Abs. 2 Nr. 2 TDDDG). Du kannst sie in deinen Browsereinstellungen löschen.</p>

<h2>E-Mail</h2>
<p>Wenn du mir schreibst, nutze ich deine Adresse und Nachricht, um zu antworten, und bewahre sie so lange auf, wie das Gespräch es erfordert (Art. 6 Abs. 1 lit. b oder f DSGVO).</p>

<h2>Links zu anderen Websites</h2>
<p>Diese Website verlinkt auf andere Websites, etwa LinkedIn, GitHub und die Projekte, die ich gebaut habe. Sobald du sie öffnest, gelten deren eigene Datenschutzerklärungen.</p>

<h2>Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft über deine Daten (Art. 15 DSGVO), auf Berichtigung (Art. 16) und Löschung (Art. 17), auf Einschränkung der Verarbeitung (Art. 18), auf Datenübertragbarkeit (Art. 20) und auf Widerspruch gegen eine Verarbeitung aufgrund berechtigter Interessen (Art. 21). Eine Einwilligung kannst du jederzeit mit Wirkung für die Zukunft widerrufen (Art. 7 Abs. 3). Schreib mir an {M}.</p>
<p>Du kannst dich außerdem bei einer Datenschutzaufsichtsbehörde beschweren, zum Beispiel beim Unabhängigen Datenschutzzentrum Saarland.</p>
<p>Da Umami und die Chat-Protokolle keine IP-Adressen speichern, kann ich Einträge in der Regel keiner Person zuordnen.</p>

<h2>Änderungen</h2>
<p>Ich passe diese Erklärung an, wenn sich die Website ändert. Das Datum oben zeigt den aktuellen Stand.</p>
'''

STYLE = '''<style>
.pv-body{display:block;max-width:760px;margin:0 auto;padding-top:clamp(24px,9vw,120px)}
.pv-body .bl-article{max-width:none}
.pv-body h1{margin:0 0 .3em;font-size:clamp(2.2rem,5vw,3.6rem);line-height:1.05;letter-spacing:-.045em}
.pv-updated{opacity:.65;font-size:.95rem}
html[lang="de"] .pv-en,html:not([lang="de"]) .pv-de{display:none}
</style>
'''


def page():
    the_nav, the_contact = cs.nav(), cs.contact()
    de = dict(cs.home_de(the_nav, the_contact)); de.update(UI_DE)
    de_json = json.dumps(de, ensure_ascii=False).replace('</', '<\\/')
    scripts = cs.SCRIPTS[:cs.SCRIPTS.index('const sideLinks')].replace('__PAGE_DE__', de_json) + '</script>\n'
    scripts += cs.SCRIPTS[cs.SCRIPTS.index('<script src="/public/vendor/lenis'):]
    desc = 'How abdulhabeeb.com handles your data: hosting, cookieless visitor statistics, optional Google Analytics, fonts and the AI chat.'
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Privacy policy", "url": f"{bl.SITE}/privacy/",
          "inLanguage": ["en", "de"], "author": bl.AUTHOR, "dateModified": "2026-12-28"}
    return bl.head('Privacy policy — Abdul Habeeb', desc, '/privacy/', '/public/resources/og-card.jpg', ld) + f'''<body>
{STYLE}<main class="page bl-page bl-post">
  {the_nav}
  <div class="bl-body pv-body" id="top">
    <article class="bl-article pv-en" lang="en">{EN}</article>
    <article class="bl-article pv-de" lang="de">{DE}</article>
  </div>

{the_contact}
</main>
{scripts}</body>
</html>
'''


def main():
    check = '--check' in sys.argv
    out = page()
    old = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else None
    if check:
        print('up to date' if old == out else 'would change: privacy')
        sys.exit(0 if old == out else 1)
    if old != out:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, 'w', encoding='utf-8') as f:
            f.write(out)
    print('built privacy page' + (' (changed)' if old != out else ' (no changes)'))


if __name__ == '__main__':
    main()
