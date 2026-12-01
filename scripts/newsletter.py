"""Build the event-calendar email (sent every two months) (HTML for Brevo) from events.json.
Usage: python3 scripts/newsletter.py YYYY-MM-DD OUT.html   (date = send date; shows events from that date to the end of the following month)
Brevo tags used: {{ contact.FIRSTNAME }}, {{ unsubscribe }}, {{ mirror }}."""
import json, sys, datetime as dt, html
send = dt.date.fromisoformat(sys.argv[1]); out = sys.argv[2]
y, m = (send.year + (send.month // 12), send.month % 12 + 1)
y2, m2 = (y + (m // 12), m % 12 + 1)
until = dt.date(y2, m2, 1) - dt.timedelta(days=1)
ev = json.load(open('events.json'))
E = lambda s: html.escape(str(s or ''))
MON = ['January','February','March','April','May','June','July','August','September','October','November','December']
CAL = 'https://neonataltraining.org/event-calendar'
def when(e):
    a = dt.date.fromisoformat(e['start']); b = dt.date.fromisoformat(e.get('end') or e['start'])
    if a == b: return f"{a.day} {MON[a.month-1][:3]}"
    if a.month == b.month: return f"{a.day}–{b.day} {MON[a.month-1][:3]}"
    return f"{a.day} {MON[a.month-1][:3]} – {b.day} {MON[b.month-1][:3]}"
def place(e):
    p = ', '.join(x for x in [e.get('city'), e.get('country')] if x)
    f = e.get('format') or ''
    if f == 'online': return 'Online'
    return p + (' · hybrid' if f == 'hybrid' else '')
up = sorted([e for e in ev if not e.get('featured') and send <= dt.date.fromisoformat(e.get('end') or e['start']) and dt.date.fromisoformat(e['start']) <= until], key=lambda e: e['start'])
feat = [e for e in ev if e.get('featured')]
rows = ''; cur = None
for e in up:
    a = dt.date.fromisoformat(e['start'])
    if (a.year, a.month) != cur:
        cur = (a.year, a.month)
        rows += f'<tr><td style="padding:22px 0 6px;font:700 13px/1.4 Arial,sans-serif;letter-spacing:1px;text-transform:uppercase;color:#2F7D7A">{MON[a.month-1]} {a.year}</td></tr>'
    tags = []
    if e.get('topic') == 'pocus': tags.append('POCUS')
    if e.get('language') == 'sv': tags.append('In Swedish')
    tag = ''.join(f'<span style="display:inline-block;background:#F3F8F8;color:#2F7D7A;font:700 11px Arial,sans-serif;border-radius:3px;padding:2px 6px;margin-left:6px">{t}</span>' for t in tags)
    rows += ('<tr><td style="padding:8px 0;border-bottom:1px solid #E3EEEE"><table role="presentation" width="100%" cellspacing="0" cellpadding="0"><tr>'
      f'<td width="92" valign="top" style="font:700 14px/1.4 Arial,sans-serif;color:#102A43">{when(e)}</td>'
      f'<td valign="top" style="font:15px/1.4 Arial,sans-serif;color:#1F2933"><a href="{E(e["url"])}" style="color:#102A43;font-weight:700;text-decoration:none">{E(e["title"])}</a>{tag}'
      f'<br><span style="font-size:13px;color:#52606D">{E(place(e))}</span></td></tr></table></td></tr>')
fb = ''
for e in feat:
    fb += ('<tr><td style="padding:18px 0 0"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#FFF9EF;border-left:5px solid #C27C0E;border-radius:6px"><tr><td style="padding:16px 18px;font:15px/1.5 Arial,sans-serif;color:#1F2933">'
      '<div style="font:700 12px Arial,sans-serif;letter-spacing:1px;text-transform:uppercase;color:#C27C0E">Our course</div>'
      f'<div style="font:700 18px/1.3 Arial,sans-serif;color:#102A43;margin:4px 0">{E(e["title"])}</div>'
      f'{when(e)} {dt.date.fromisoformat(e["start"]).year} · Gothenburg, Sweden. Three days of lectures and workshops, then a full hands-on day.<br>'
      f'<a href="https://neonataltraining.org/registration" style="display:inline-block;margin-top:10px;background:#2F7D7A;color:#fff;font:700 14px Arial,sans-serif;text-decoration:none;border-radius:5px;padding:9px 16px">Programme and registration</a>'
      '</td></tr></table></td></tr>')
month_name = f"{MON[send.month-1]} {send.year}"
range_name = f"{MON[send.month-1]} – {MON[m-1]} {y}" if y == send.year else f"{MON[send.month-1]} {send.year} – {MON[m-1]} {y}"
doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Neonatal event calendar – {month_name}</title></head>
<body style="margin:0;padding:0;background:#EEF3F3">
<div style="display:none;max-height:0;overflow:hidden">{len(up)} upcoming courses and conferences in neonatology and neonatal POCUS.</div>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#EEF3F3"><tr><td align="center" style="padding:20px 10px">
<table role="presentation" width="600" cellspacing="0" cellpadding="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:8px;overflow:hidden">
<tr><td style="background:#102A43;padding:26px 28px;text-align:left">
 <div style="font:700 12px Arial,sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:#94C5C4">Neonatal Training Gothenburg</div>
 <div style="font:700 26px/1.2 Arial,sans-serif;color:#ffffff;margin-top:6px">Neonatal event calendar</div>
 <div style="font:15px Arial,sans-serif;color:#cfe6e5;margin-top:4px">{range_name}</div></td></tr>
<tr><td style="padding:24px 28px 8px;font:15px/1.6 Arial,sans-serif;color:#1F2933">
 Hi {{{{ contact.FIRSTNAME }}}},<br><br>
 Here are the courses, conferences and webinars in neonatology and neonatal POCUS coming up in the next two months. The full list, with filters and calendar downloads, is on our website.
</td></tr>
<tr><td style="padding:0 28px"><table role="presentation" width="100%" cellspacing="0" cellpadding="0">{fb}{rows}</table></td></tr>
<tr><td align="center" style="padding:26px 28px 8px">
 <a href="{CAL}" style="display:inline-block;background:#102A43;color:#ffffff;font:700 15px Arial,sans-serif;text-decoration:none;border-radius:6px;padding:12px 22px">See the full calendar</a></td></tr>
<tr><td style="padding:14px 28px 26px;font:14px/1.6 Arial,sans-serif;color:#3d4b5c;text-align:center">
 Organising a course or conference? <a href="{CAL}" style="color:#2F7D7A;font-weight:700">Add your event</a> and we will include it after checking.</td></tr>
<tr><td style="background:#F3F8F8;padding:18px 28px;font:12px/1.6 Arial,sans-serif;color:#52606D;text-align:center">
 You get this email because you signed up for the event calendar on neonataltraining.org.<br>
 Neonatal Training Gothenburg · <a href="mailto:info@neonataltraining.org" style="color:#52606D">info@neonataltraining.org</a><br>
 <a href="{{{{ unsubscribe }}}}" style="color:#2F7D7A">Unsubscribe</a> · <a href="https://neonataltraining.org/privacy" style="color:#2F7D7A">Privacy policy</a> · <a href="{{{{ mirror }}}}" style="color:#2F7D7A">View in browser</a></td></tr>
</table></td></tr></table></body></html>'''
open(out, 'w').write(doc)
print(len(up), 'events,', until)
