import csv
import os
import re
from datetime import date
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data' / 'leads.csv'
OUT_DIR = ROOT / 'reports'
RUN_DATE = os.environ.get('REPORT_DATE', date.today().isoformat())
MAX_LEADS = 10
FIELDS = ['store_name','category','city','area','phone','email','website','instagram_url','whatsapp_url','rating','rating_count','features','source_url','source_checked_at','verification_status','notes']

def clean(value):
    return (value or '').strip()

def tailored_draft(row):
    name = clean(row.get('store_name')) or 'فريق المتجر'
    category = clean(row.get('category')) or 'الأزياء'
    area, city = clean(row.get('area')), clean(row.get('city'))
    location = '، '.join(x for x in (area, city) if x)
    detail = f' ولاحظنا وجودكم في {location}' if location else ''
    return (f'أهلًا بفريق {name}،\n\nنجهز في لقطة موضه حلولًا لمتاجر {category} تساعد على تنظيم والرد على استفسارات العملاء عبر WhatsApp وInstagram بشكل أسرع، مع تقليل الرسائل الفائتة وتحسين متابعة الطلبات{detail}.\n\nهل يناسبكم أن نرسل نبذة مختصرة عن الفكرة؟\n\n— فريق لقطة موضه')

def load_rows():
    if not INPUT.exists(): return []
    with INPUT.open('r', encoding='utf-8-sig', newline='') as f:
        rows = [{k: clean(v) for k, v in row.items()} for row in csv.DictReader(f)]
    seen, unique = set(), []
    for row in rows:
        if not any(row.get(k) for k in ('store_name','website','instagram_url','phone')): continue
        key = (row.get('website') or row.get('instagram_url') or row.get('phone') or row.get('store_name')).lower().rstrip('/')
        if key in seen: continue
        seen.add(key); unique.append(row)
    return unique[:MAX_LEADS]

def style_sheet(ws):
    ws.freeze_panes = 'A2'
    ws.auto_filter.ref = ws.dimensions
    for cell in ws[1]:
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', fgColor='243B53')
        cell.alignment = Alignment(wrap_text=True, vertical='top')
    for col in ws.columns:
        letter = get_column_letter(col[0].column)
        longest = max((len(str(c.value or '')) for c in col[:50]), default=10)
        ws.column_dimensions[letter].width = min(max(longest + 2, 14), 42)
    for row in ws.iter_rows(min_row=2):
        for cell in row: cell.alignment = Alignment(wrap_text=True, vertical='top')

def main():
    rows = load_rows()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f'loqta_modah_leads_{RUN_DATE}.xlsx'
    wb = Workbook(); summary = wb.active; summary.title = 'Summary'
    for item in [['Metric','Value'],['Report date',RUN_DATE],['Unique prospects included',len(rows)],['Daily target',MAX_LEADS],['Target status','Target met' if len(rows) >= MAX_LEADS else 'Below target — more verified leads needed'],['Outreach status','DRAFTS ONLY — no messages sent'],['Research status','Input records only; verify sources and contact details'],['Email delivery','Not configured — download the workflow artifact'],[],['Store','City','Area','Verification','Source']]: summary.append(item)
    for row in rows: summary.append([row.get('store_name',''),row.get('city',''),row.get('area',''),row.get('verification_status',''),row.get('source_url','')])
    all_ws = wb.create_sheet('All Leads'); all_ws.append(FIELDS + ['draft_message'])
    used = {'summary','all leads'}
    for row in rows:
        all_ws.append([row.get(field,'') for field in FIELDS] + [tailored_draft(row)])
        base = re.sub(r'[\\/*?:\[\]]', '', row.get('store_name') or 'Store').strip()[:25] or 'Store'
        name, n = base, 1
        while name.lower() in used:
            suffix = f' {n}'; name = base[:31-len(suffix)] + suffix; n += 1
        used.add(name.lower()); ws = wb.create_sheet(name); ws.append(['Field','Value'])
        for field in FIELDS: ws.append([field,row.get(field,'')])
        ws.append(['draft_message',tailored_draft(row)]); ws.append(['approval_status','Pending owner approval — do not send']); style_sheet(ws)
    style_sheet(summary); style_sheet(all_ws); wb.save(path)
    print(f'Report created: {path}'); print(f'Unique prospects: {len(rows)} / {MAX_LEADS}'); print('No outreach sent.')
    if len(rows) < MAX_LEADS: print('NOTICE: target not met; missing records were not fabricated.')

if __name__ == '__main__': main()
