import json, re, time, urllib.request, zipfile, xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).parent
docx = root / 'AI CPLI Colombia_revision_final_50_referencias_20260921.docx'
txt = root / 'referencias_bibliograficas_50doi_20260920_234121.txt'
z = zipfile.ZipFile(docx)
ns = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
xml = ET.fromstring(z.read('word/document.xml'))
paras = [''.join(t.text or '' for t in p.findall('.//w:t', ns)) for p in xml.findall('.//w:p', ns)]
body = '\n'.join(paras)
refs = body.split('REFERENCIAS', 1)[-1]
ref_entries = re.findall(r'(?m)^\s*(\d+)\.\s+(.+?)(?=\n\s*\d+\.\s+|\Z)', refs, re.S)
dois = re.findall(r'https?://doi\.org/([^\s,;]+)', refs)
curated = txt.read_text(encoding='utf-8', errors='replace')
curated_dois = re.findall(r'https?://doi\.org/([^\s,;]+)', curated)

def check(doi):
    url = 'https://api.crossref.org/works/' + doi.rstrip('.,;)')
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'CPLI-reference-audit/1.0'})
        m = json.load(urllib.request.urlopen(req, timeout=20))['message']
        titles = m.get('title') or ['']
        venues = m.get('container-title') or ['']
        return doi, titles[0], venues[0], m.get('published-print',m.get('published-online',{})).get('date-parts',[[]])[0], None
    except Exception as e:
        return doi, '', '', [], str(e)

checks = []
for doi in dois:
    result = check(doi)
    if result[-1] and '429' in result[-1]:
        time.sleep(2.0)
        result = check(doi)
    checks.append(result)
    time.sleep(1.0)
clean = lambda values: {d.rstrip('.,;)') for d in values}
out = ['Citation/reference audit (Crossref DOI lookup)', f'DOCX refs parsed: {len(ref_entries)}', f'DOIs in DOCX references: {len(dois)}', f'DOI entries in curated TXT (includes repeats): {len(curated_dois)}', f'Unique DOI sets equal: {clean(dois)==clean(curated_dois)}', '']
for i,(doi,title,journal,date,error) in enumerate(checks,1):
    out.append(f'{i:02d}. {doi} | {title} | {journal} | {date} | {error or "OK"}')
out += ['', 'IN-TEXT AUTHOR-YEAR CITATION TOKENS (sample/deduplicated):']
tokens = sorted(set(re.findall(r'\(([A-ZÁÉÍÓÚÑ][A-Za-zÀ-ÿ\-\' ]{1,45}(?: et al\.)?,?\s*(?:&\s*[A-Z][A-Za-zÀ-ÿ\-\' ]{1,35})?,?\s*\d{4}[a-z]?)\)', body)))
out.extend(tokens)
(root/'AUDITORIA_REFERENCIAS_CROSSREF.txt').write_text('\n'.join(out),encoding='utf-8')
print('\n'.join(out[:14]))
