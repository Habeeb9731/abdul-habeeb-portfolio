#!/usr/bin/env python3
"""Generate /privacy/index.html, the privacy policy, in the case-study layout (English, with German
through the site's language toggle).

Navigation, footer, side navigation and shared scripts come from the case-study generator, so the
page stays in sync with the rest of the site. Every text has a data-i18n key; German is in the
same tuples as the English.

Update the policy whenever the site starts or stops using a service, and bump UPDATED_*.

Usage:
  python3 tools/privacy/build.py          write the page
  python3 tools/privacy/build.py --check  exit 1 if it would change (no writes)
"""
import importlib.util, json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'privacy', 'index.html')
URL = 'https://abdulhabeeb.com/privacy/'
HERO = '/public/resources/privacy/hero.jpg'
UPDATED = ('28 December 2026', '28. Dezember 2026', '2026-12-28')
EMAIL = 'hello@abdulhabeeb.com'

spec = importlib.util.spec_from_file_location('case_build', os.path.join(ROOT, 'tools', 'case-studies', 'build.py'))
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)

M = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
EXT = lambda href, text: f'<a href="{href}" target="_blank" rel="noopener">{text} ↗</a>'

HERO_TEXT = {
    'label': ('Legal · Privacy', 'Rechtliches · Datenschutz'),
    'title': ('Privacy policy', 'Datenschutzerklärung'),
    'summary': ('How this site handles your data, in plain words: what is collected, why, where it goes, and what you can do about it.',
                'Wie diese Website mit deinen Daten umgeht, in klaren Worten: was erfasst wird, warum, wohin es geht und was du tun kannst.'),
    'email': ('Ask a question', 'Frage stellen'),
    'rights': ('Your rights', 'Deine Rechte'),
    'back': ('← Home', '← Startseite'),
}

META = [
    (('Responsible', 'Verantwortlich'), ('Abdul Habeeb, Saarbrücken', 'Abdul Habeeb, Saarbrücken')),
    (('Last updated', 'Stand'), (UPDATED[0], UPDATED[1])),
    (('Cookies', 'Cookies'), ('None, unless you allow Google Analytics', 'Keine, außer du erlaubst Google Analytics')),
    (('Contact', 'Kontakt'), (EMAIL, EMAIL)),
]

ICON = {
    'top': cs.SIDE_ICONS['top'],
    'summary': cs.SIDE_ICONS['overview'],
    'hosting': '<rect x="3.5" y="4" width="17" height="7" rx="2"/><rect x="3.5" y="13" width="17" height="7" rx="2"/><path d="M7.5 7.5h.01M7.5 16.5h.01"/>',
    'stats': cs.SIDE_ICONS['data'],
    'chat': cs.SIDE_ICONS['client'],
    'storage': '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.5"/><path d="M4.5 5.5v13c0 1.4 3.4 2.5 7.5 2.5s7.5-1.1 7.5-2.5v-13"/><path d="M4.5 12c0 1.4 3.4 2.5 7.5 2.5s7.5-1.1 7.5-2.5"/>',
    'rights': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    'more': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
}

# (id, panel or plain, side-nav tip, label, heading, blocks). Every text is (English, German).
# Blocks: ('p', text) · ('h3', text) · ('cards', [(icon, title, text)]) · ('list', [(key, value)])
SECTIONS = [
    ('summary', 'panel', ('In short', 'Kurz gesagt'), ('In short', 'Kurz gesagt'),
     ('What this site does <span>with your data.</span>', 'Was diese Website <span>mit deinen Daten macht.</span>'), [
        ('cards', [
            ('lock', ('No cookies by default', 'Standardmäßig keine Cookies'),
             ('The site sets no cookies unless you allow Google Analytics on the home page.',
              'Die Website setzt keine Cookies, außer du erlaubst Google Analytics auf der Startseite.')),
            ('chart', ('Cookieless statistics', 'Statistik ohne Cookies'),
             ('Visits are counted with Umami on my own server. It stores no IP addresses.',
              'Besuche zähle ich mit Umami auf meinem eigenen Server. Es speichert keine IP-Adressen.')),
            ('chat', ('The AI chat is optional', 'Der KI-Chat ist freiwillig'),
             ('If you ask the AI something, your question goes to Anthropic to write the answer.',
              'Wenn du die KI etwas fragst, geht deine Frage an Anthropic, um die Antwort zu schreiben.')),
            ('layers', ('Fonts and icons', 'Schriften und Icons'),
             ('Fonts load from Google and some icons from jsDelivr, which see your IP address.',
              'Schriften kommen von Google, einige Icons von jsDelivr. Beide sehen deine IP-Adresse.')),
        ]),
    ]),
    ('hosting', 'plain', ('Hosting', 'Hosting'), ('Hosting', 'Hosting'),
     ('Where the site runs, <span>and what it loads.</span>', 'Wo die Website läuft <span>und was sie lädt.</span>'), [
        ('p', (f'This site is delivered by Cloudflare Pages (Cloudflare, Inc., USA). When you open a page, Cloudflare processes your IP address, browser details, the page requested and the time, to deliver the site and protect it against attacks. The legal basis is my legitimate interest in running a secure website (Art. 6(1)(f) GDPR). Cloudflare is certified under the EU-US Data Privacy Framework. {EXT("https://www.cloudflare.com/privacypolicy/", "Cloudflare’s privacy policy")}',
               f'Diese Website wird über Cloudflare Pages (Cloudflare, Inc., USA) ausgeliefert. Wenn du eine Seite aufrufst, verarbeitet Cloudflare deine IP-Adresse, Angaben zu deinem Browser, die aufgerufene Seite und den Zeitpunkt, um die Website auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist mein berechtigtes Interesse an einer sicheren Website (Art. 6 Abs. 1 lit. f DSGVO). Cloudflare ist nach dem EU-US Data Privacy Framework zertifiziert. {EXT("https://www.cloudflare.com/de-de/privacypolicy/", "Datenschutzerklärung von Cloudflare")}')),
        ('h3', ('Fonts and icons', 'Schriften und Icons')),
        ('p', ('The fonts DM Sans and Instrument Serif are loaded from Google Fonts (Google Ireland Limited), and the technology icons on the home page from the jsDelivr network. To deliver them, your browser connects to their servers, which receive your IP address. The legal basis is my legitimate interest in showing the site consistently (Art. 6(1)(f) GDPR).',
               'Die Schriften DM Sans und Instrument Serif werden von Google Fonts (Google Ireland Limited) geladen, die Technologie-Icons auf der Startseite über das jsDelivr-Netzwerk. Dafür verbindet sich dein Browser mit deren Servern, die deine IP-Adresse erhalten. Rechtsgrundlage ist mein berechtigtes Interesse an einer einheitlichen Darstellung (Art. 6 Abs. 1 lit. f DSGVO).')),
    ]),
    ('stats', 'panel', ('Statistics', 'Statistik'), ('Statistics', 'Statistik'),
     ('Counting visits, <span>without cookies.</span>', 'Besuche zählen, <span>ohne Cookies.</span>'), [
        ('p', ('I count visits with Umami, an open-source analytics tool that I run on a server rented from Hetzner Online GmbH in Finland (EU). Requests to it pass through Cloudflare.',
               'Ich zähle Besuche mit Umami, einem Open-Source-Analysetool, das ich auf einem gemieteten Server der Hetzner Online GmbH in Finnland (EU) betreibe. Anfragen dorthin laufen über Cloudflare.')),
        ('p', ('Umami records the page you view, the page you came from, your browser, operating system, device type, screen size and language, and your country, region and city, worked out from your IP address. Your IP address itself is not stored. To count unique visitors, Umami stores a one-way code calculated from your IP address, your browser details and a value that changes every month. It cannot be turned back into your IP address, and it lets me see that two visits in the same month came from the same browser, not who you are.',
               'Umami erfasst die aufgerufene Seite, die Seite, von der du kommst, deinen Browser, dein Betriebssystem, Gerätetyp, Bildschirmgröße und Sprache sowie Land, Region und Stadt, ermittelt aus deiner IP-Adresse. Die IP-Adresse selbst wird nicht gespeichert. Um eindeutige Besucher zu zählen, speichert Umami einen Einweg-Code aus deiner IP-Adresse, deinen Browserangaben und einem Wert, der sich jeden Monat ändert. Er lässt sich nicht in deine IP-Adresse zurückrechnen und zeigt mir nur, dass zwei Besuche im selben Monat vom selben Browser kamen, nicht wer du bist.')),
        ('p', ('Umami sets no cookies and stores nothing on your device. The data stays on my server and is not shared. The legal basis is my legitimate interest in understanding how the site is used (Art. 6(1)(f) GDPR).',
               'Umami setzt keine Cookies und speichert nichts auf deinem Gerät. Die Daten bleiben auf meinem Server und werden nicht weitergegeben. Rechtsgrundlage ist mein berechtigtes Interesse daran, zu verstehen, wie die Website genutzt wird (Art. 6 Abs. 1 lit. f DSGVO).')),
        ('h3', ('Google Analytics, only with your consent', 'Google Analytics, nur mit deiner Einwilligung')),
        ('p', ('The home page asks whether I may use Google Analytics. Nothing from Google Analytics loads unless you click “Allow”.',
               'Die Startseite fragt, ob ich Google Analytics verwenden darf. Solange du nicht auf „Erlauben“ klickst, wird nichts von Google Analytics geladen.')),
        ('p', ('If you allow it, the site loads Google Analytics 4 and Google Tag Manager from Google Ireland Limited. They set cookies (such as <code>_ga</code>) that recognise your browser on later visits, and collect how you use the site. Advertising features are turned off. Data may be transferred to Google LLC in the USA, which is certified under the EU-US Data Privacy Framework. The legal basis is your consent (Art. 6(1)(a) GDPR and § 25(1) TDDDG).',
               'Wenn du zustimmst, lädt die Website Google Analytics 4 und den Google Tag Manager von der Google Ireland Limited. Dabei werden Cookies gesetzt (etwa <code>_ga</code>), die deinen Browser bei späteren Besuchen wiedererkennen, und es wird erfasst, wie du die Website nutzt. Werbefunktionen sind ausgeschaltet. Daten können an die Google LLC in den USA übermittelt werden, die nach dem EU-US Data Privacy Framework zertifiziert ist. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO und § 25 Abs. 1 TDDDG).')),
        ('p', (f'You can withdraw your consent at any time with “Privacy settings” in the footer of the home page. Your choice is saved in your browser. {EXT("https://policies.google.com/privacy", "Google’s privacy policy")}',
               f'Du kannst deine Einwilligung jederzeit über „Datenschutzeinstellungen“ in der Fußzeile der Startseite widerrufen. Deine Wahl wird in deinem Browser gespeichert. {EXT("https://policies.google.com/privacy?hl=de", "Datenschutzerklärung von Google")}')),
    ]),
    ('chat', 'plain', ('AI chat', 'KI-Chat'), ('AI chat', 'KI-Chat'),
     ('When you ask <span>the AI.</span>', 'Wenn du <span>die KI fragst.</span>'), [
        ('p', (f'The chat on the home page and the summaries and questions on case-study pages use Claude, an AI model by Anthropic PBC (USA). Using them is optional. When you ask something, your question and the last few messages of the conversation are sent, through Cloudflare, to Anthropic to write the answer. {EXT("https://www.anthropic.com/legal/privacy", "Anthropic’s privacy policy")}',
               f'Der Chat auf der Startseite sowie die Zusammenfassungen und Fragen auf den Fallstudien-Seiten nutzen Claude, ein KI-Modell der Anthropic PBC (USA). Die Nutzung ist freiwillig. Wenn du etwas fragst, werden deine Frage und die letzten Nachrichten des Gesprächs über Cloudflare an Anthropic geschickt, um die Antwort zu schreiben. {EXT("https://www.anthropic.com/legal/privacy", "Datenschutzerklärung von Anthropic")}')),
        ('p', ('On my side, questions and answers are kept for 30 days, without your IP address, so I can see what visitors ask. To limit each visitor to a few questions a day, a one-way code of your IP address, made with a secret value, is kept for up to 48 hours. Please don’t enter personal information in the chat. The legal basis is my legitimate interest in offering and protecting the chat (Art. 6(1)(f) GDPR).',
               'Bei mir werden Fragen und Antworten 30 Tage lang ohne deine IP-Adresse gespeichert, damit ich sehe, was Besucher fragen. Um jeden Besucher auf wenige Fragen am Tag zu begrenzen, wird ein Einweg-Code deiner IP-Adresse, gebildet mit einem geheimen Wert, bis zu 48 Stunden gespeichert. Bitte gib im Chat keine persönlichen Daten ein. Rechtsgrundlage ist mein berechtigtes Interesse daran, den Chat anzubieten und vor Missbrauch zu schützen (Art. 6 Abs. 1 lit. f DSGVO).')),
    ]),
    ('storage', 'panel', ('Your browser', 'Dein Browser'), ('Your browser', 'Dein Browser'),
     ('What stays <span>on your device.</span>', 'Was <span>auf deinem Gerät bleibt.</span>'), [
        ('list', [
            (('Theme', 'Farbschema'), ('Light or dark, so the site looks the way you chose.', 'Hell oder dunkel, damit die Website so aussieht, wie du es gewählt hast.')),
            (('Language', 'Sprache'), ('English or German.', 'Englisch oder Deutsch.')),
            (('Analytics choice', 'Analyse-Wahl'), ('Whether you allowed or declined Google Analytics.', 'Ob du Google Analytics erlaubt oder abgelehnt hast.')),
            (('Chat greeting', 'Chat-Begrüßung'), ('Whether the chat has already said hello in this visit.', 'Ob der Chat dich bei diesem Besuch schon begrüßt hat.')),
        ]),
        ('p', ('These settings are not sent to me and are needed for the features you use (§ 25(2) no. 2 TDDDG). You can delete them in your browser settings.',
               'Diese Einstellungen werden nicht an mich gesendet und sind für die Funktionen nötig, die du nutzt (§ 25 Abs. 2 Nr. 2 TDDDG). Du kannst sie in deinen Browsereinstellungen löschen.')),
    ]),
    ('rights', 'plain', ('Your rights', 'Deine Rechte'), ('Your rights', 'Deine Rechte'),
     ('What you <span>can ask for.</span>', 'Was du <span>verlangen kannst.</span>'), [
        ('list', [
            (('Access', 'Auskunft'), ('Which data I have about you (Art. 15 GDPR).', 'Welche Daten ich über dich habe (Art. 15 DSGVO).')),
            (('Correction and deletion', 'Berichtigung und Löschung'), ('Fix wrong data or have it deleted (Art. 16 and 17).', 'Falsche Daten berichtigen oder löschen lassen (Art. 16 und 17).')),
            (('Restriction and portability', 'Einschränkung und Übertragbarkeit'), ('Limit how it is used, or get it in a portable format (Art. 18 and 20).', 'Die Nutzung einschränken oder die Daten in einem übertragbaren Format erhalten (Art. 18 und 20).')),
            (('Objection', 'Widerspruch'), ('Object to processing based on legitimate interest (Art. 21).', 'Einer Verarbeitung aufgrund berechtigter Interessen widersprechen (Art. 21).')),
            (('Withdraw consent', 'Einwilligung widerrufen'), ('At any time, with effect for the future (Art. 7(3)).', 'Jederzeit, mit Wirkung für die Zukunft (Art. 7 Abs. 3).')),
        ]),
        ('p', (f'Write to {M}. You can also complain to a data protection authority, for example the Unabhängiges Datenschutzzentrum Saarland. Because Umami and the chat logs store no IP addresses, I usually cannot find records that belong to you.',
               f'Schreib mir an {M}. Du kannst dich außerdem bei einer Datenschutzaufsichtsbehörde beschweren, zum Beispiel beim Unabhängigen Datenschutzzentrum Saarland. Da Umami und die Chat-Protokolle keine IP-Adressen speichern, kann ich Einträge in der Regel keiner Person zuordnen.')),
    ]),
    ('more', 'panel', ('Email and links', 'E-Mail und Links'), ('Email and links', 'E-Mail und Links'),
     ('Email, links <span>and changes.</span>', 'E-Mail, Links <span>und Änderungen.</span>'), [
        ('p', ('If you email me, I use your address and message to reply, and keep them as long as the conversation needs (Art. 6(1)(b) or (f) GDPR).',
               'Wenn du mir schreibst, nutze ich deine Adresse und Nachricht, um zu antworten, und bewahre sie so lange auf, wie das Gespräch es erfordert (Art. 6 Abs. 1 lit. b oder f DSGVO).')),
        ('p', ('This site links to other sites, such as LinkedIn, GitHub and the projects I built. Their own privacy policies apply once you open them.',
               'Diese Website verlinkt auf andere Websites, etwa LinkedIn, GitHub und die Projekte, die ich gebaut habe. Sobald du sie öffnest, gelten deren eigene Datenschutzerklärungen.')),
        ('p', ('I update this policy when the site changes. The date at the top shows the latest version.',
               'Ich passe diese Erklärung an, wenn sich die Website ändert. Das Datum oben zeigt den aktuellen Stand.')),
    ]),
]

STYLE = '''<style>
.pv-text>p{max-width:820px;margin-top:16px;line-height:1.7}
.pv-text h3{max-width:820px;margin-top:34px;font-size:1.25rem;font-weight:400;letter-spacing:-.02em}
.pv-text a{text-decoration:underline;text-underline-offset:3px}
.pv-text .cs-list{margin-top:22px}
.pv-text code{font-size:.9em}
.cs-meta dd{overflow-wrap:anywhere}
.cs-hero-bg{filter:blur(7px) saturate(.9);transform:scale(1.08)}
</style>
'''


def page():
    de = OrderedDict()

    def t(key, pair):
        de[key] = pair[1]
        return pair[0]

    sections = ''
    for sid, kind, _, label, h2, blocks in SECTIONS:
        body = ''
        for n, (btype, val) in enumerate(blocks):
            k = f'{sid}_{n}'
            if btype == 'p':
                body += f'<p data-i18n="{k}">{t(k, val)}</p>'
            elif btype == 'h3':
                body += f'<h3 data-i18n="{k}">{t(k, val)}</h3>'
            elif btype == 'cards':
                body += '<div class="cs-cards is-four">' + ''.join(
                    f'<article class="cs-card">{cs.icon(ic)}<h3 data-i18n="{k}_{i}t">{t(f"{k}_{i}t", tt)}</h3><p data-i18n="{k}_{i}d">{t(f"{k}_{i}d", dd)}</p></article>'
                    for i, (ic, tt, dd) in enumerate(val)) + '</div>'
            elif btype == 'list':
                body += '<ul class="cs-list">' + ''.join(
                    f'<li><strong data-i18n="{k}_{i}k">{t(f"{k}_{i}k", kk)}</strong><span data-i18n="{k}_{i}v">{t(f"{k}_{i}v", vv)}</span></li>'
                    for i, (kk, vv) in enumerate(val)) + '</ul>'
        sections += (f'  <section class="cs-{kind} pv-text" id="{sid}">\n'
                     f'    <span class="label" data-i18n="{sid}_label">{t(sid + "_label", label)}</span>\n'
                     f'    <h2 data-i18n="{sid}_h">{t(sid + "_h", h2)}</h2>\n    {body}\n  </section>\n\n')

    h = {k: t(f'pv_{k}', v) for k, v in HERO_TEXT.items()}
    meta = ''.join(f'<div><dt data-i18n="pv_m{i}k">{t(f"pv_m{i}k", k)}</dt><dd data-i18n="pv_m{i}v">{t(f"pv_m{i}v", v)}</dd></div>' for i, (k, v) in enumerate(META))

    nav_items = [('top', ('Intro', 'Intro'))] + [(s[0], s[2]) for s in SECTIONS]
    sidenav = ('<button class="cs-sidetab" type="button" aria-expanded="false" aria-controls="csSidenav" aria-label="Jump to section"><span class="cs-sidetab-icon"><svg viewBox="0 0 24 24" aria-hidden="true">' + ICON['top'] + '</svg></span></button>'
               + '<nav class="cs-sidenav" id="csSidenav" aria-label="Privacy policy sections"><span class="cs-sidenav-indicator" aria-hidden="true"></span>'
               + ''.join(f'<a href="#{i}" aria-label="{tip[0]}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[i]}</svg><span class="cs-tip" data-i18n="sn_pv_{i}">{t("sn_pv_" + i, tip)}</span></a>' for i, tip in nav_items)
               + '</nav>')

    the_nav, the_contact = cs.nav(), cs.contact()
    page_de = OrderedDict(cs.home_de(the_nav, the_contact))
    page_de.update(de)
    de_json = json.dumps(page_de, ensure_ascii=False).replace('</', '<\\/')
    scripts = cs.SCRIPTS.replace('__PAGE_DE__', de_json).replace('__CHARTS__', '')

    desc = 'How abdulhabeeb.com handles your data: hosting, cookieless visitor statistics, optional Google Analytics, fonts and the AI chat.'
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Privacy policy", "url": URL, "inLanguage": ["en", "de"],
          "dateModified": UPDATED[2], "author": {"@type": "Person", "@id": "https://abdulhabeeb.com/#person", "name": "Abdul Habeeb", "url": "https://abdulhabeeb.com/"}}
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Privacy policy — Abdul Habeeb</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{URL}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Privacy policy — Abdul Habeeb" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{URL}" />
  <meta property="og:image" content="https://abdulhabeeb.com/public/resources/og-card.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/styles.css?v={cs.ASSET_VERSION}" />
  <link rel="stylesheet" href="/case-study.css?v={cs.ASSET_VERSION}" />
  <script>try{{if(localStorage.getItem('theme')==='dark')document.documentElement.classList.add('dark-pre')}}catch(e){{}}</script>
  <script defer src="https://stats.abdulhabeeb.com/s.js" data-website-id="e78ed5bf-90fc-4b20-9b2a-c5c45077b0c9" data-domains="abdulhabeeb.com,www.abdulhabeeb.com"></script>
{STYLE}</head>
<body>
<main class="cs-page">
  {the_nav}
  {sidenav}
  <section class="cs-hero" id="top">
    <img class="cs-hero-bg" src="{HERO}" alt="" />
    <a class="cs-back" href="/" data-i18n="pv_back">{h['back']}</a>
    <div>
      <span class="label" data-i18n="pv_label">{h['label']}</span>
      <h1 data-i18n="pv_title">{h['title']}</h1>
      <p data-i18n="pv_summary">{h['summary']}</p>
      <div class="cs-hero-actions"><a class="button is-solid" href="mailto:{EMAIL}"><b class="btn-text" data-i18n="pv_email">{h['email']}</b> <span>↗</span></a><a class="button is-ghost" href="#rights"><b class="btn-text" data-i18n="pv_rights">{h['rights']}</b> <span>↓</span></a></div>
    </div>
  </section>

  <dl class="cs-meta">{meta}</dl>

{sections}{the_contact}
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
