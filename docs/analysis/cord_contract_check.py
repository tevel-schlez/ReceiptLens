"""Measure how many CORD v2 dev-split ground-truth receipts satisfy the Arithmetic Contract.

Evidence for docs/domain-model.md section 10 (issue #3). It downloads the 100 dev
("validation") labels (text only, no images) from the Hugging Face datasets-server
API into a cache folder.

Usage: python docs/analysis/cord_contract_check.py [cache_dir]
"""
import json, os, re, sys, urllib.request
API = "https://datasets-server.huggingface.co/rows?dataset=naver-clova-ix%2Fcord-v2&config=default&split=validation&offset={o}&length=50"
cache = sys.argv[1] if len(sys.argv) > 1 else ".cache/cord-dev"
os.makedirs(cache, exist_ok=True)
for o in (0, 50):
    path = os.path.join(cache, f"rows_{o}.json")
    if not os.path.exists(path):
        urllib.request.urlretrieve(API.format(o=o), path)
def norm(s):
    """Receipt amount text -> integer rupiah. '45,500'/'45.500'/'154 000'/'Rp 42000.00'/'@ 12.000' -> int; '5272.73' rounds."""
    s = (s[0] if isinstance(s, list) else str(s)).strip()
    neg = s.startswith('-') or s.startswith('(')
    s = re.sub(r'[^0-9.,]', '', s)
    if not re.search(r'\d', s): return None
    m = re.fullmatch(r'(.*?)[.,](\d{1,2})', s)      # 1-2 trailing digits = decimal part
    v = round(float(re.sub(r'[.,]', '', m[1]) + '.' + m[2])) if m else int(re.sub(r'[.,]', '', s))
    return -v if neg else v
assert [norm(x) for x in ['45,500','23.000','154 000','Rp 42000.00','@ 12.000','Rp 5272.73','0.00','-5,000']] == [45500,23000,154000,42000,12000,5273,0,-5000]

rows = []
for f in sorted(os.path.join(cache, n) for n in os.listdir(cache) if n.startswith('rows_')):
    rows += [r['row'] for r in json.load(open(f, encoding='utf-8'))['rows']]
def check(g, tol, variant):
    st = g.get('sub_total') if isinstance(g.get('sub_total'), dict) else {}
    tt = g.get('total') if isinstance(g.get('total'), dict) else {}
    items = g['menu'] if isinstance(g['menu'], list) else [g['menu']]
    lines = [norm(i.get('price')) for i in items if isinstance(i, dict)]
    if 'total_price' not in tt or not lines or None in lines: return 'not_checkable'
    total = norm(tt['total_price']); L = sum(lines)
    tax, svc = (norm(st.get(k, '0')) or 0 for k in ('tax_price', 'service_price'))
    disc = abs(norm(st.get('discount_price', '0')) or 0)
    eq = lambda a, b: abs(a - b) <= tol
    if variant == 'brief':                          # P1 brief as written: subtotal required
        if 'subtotal_price' not in st: return 'fail'
        sub = norm(st['subtotal_price'])
        return 'pass' if eq(L, sub) and eq(sub + tax + svc, total) else 'fail'
    sub = norm(st['subtotal_price']) if 'subtotal_price' in st else L    # missing subtotal -> use line sum
    r1 = eq(L, sub) or eq(L, sub + tax) or eq(L, sub + tax + svc)       # lines may already include tax/service
    r2 = eq(sub + tax + svc - disc, total) or eq(sub - disc, total) or eq(L - disc, total)
    return 'pass' if r1 and r2 else 'fail'
def qty(s):
    """Quantity text -> number. '1X'/'2 x'/'x1'/'*2'/'1.00'/'.5' -> float."""
    m = re.search(r'\d*[.,]?\d+', str(s[0] if isinstance(s, list) else s))
    return float(m[0].replace(',', '.')) if m else None
assert [qty(x) for x in ['1X', '2 x', 'x1', '*2', '1.00', '.5', '1Prs']] == [1, 2, 1, 2, 1, 0.5, 1]

TREATMENTS = ('added', 'included', 'lines_include_tax', 'lines_include_tax_and_service')  # VAL-13 order
def check_adr2(g, tol):
    """ADR 2 rules as written in openspec receipt-validation VAL-08..VAL-13. Returns (result, reason)."""
    st = g.get('sub_total') if isinstance(g.get('sub_total'), dict) else {}
    tt = g.get('total') if isinstance(g.get('total'), dict) else {}
    items = [i for i in (g['menu'] if isinstance(g['menu'], list) else [g['menu']]) if isinstance(i, dict)]
    if 'total_price' not in tt: return 'not_checkable', 'no total'        # VAL-08: total never counts as 0
    eq = lambda a, b: abs(a - b) <= tol
    amt = lambda d, k: norm(d[k]) if k in d else 0                          # VAL-08: Not Printed counts as 0
    # VAL-10 Line Rule, only where quantity, unit price and line amount are all printed
    lines = [eq(round(qty(i['cnt']) * norm(i['unitprice'])) - abs(amt(i, 'discountprice')), norm(i['price']))
             for i in items if all(k in i for k in ('cnt', 'unitprice', 'price'))]
    if False in lines: return 'fail', 'line rule'
    # VAL-11 line amounts include priced sub-items (CORD dev has no voided items)
    subs = [s for i in items for s in (i['sub'] if isinstance(i.get('sub'), list) else [i.get('sub')]) if isinstance(s, dict)]
    L = [amt(x, 'price') for x in items + subs]
    total, tax, svc, oth = norm(tt['total_price']), amt(st, 'tax_price'), amt(st, 'service_price'), amt(st, 'othersvc_price')
    disc = abs(amt(st, 'discount_price') or 0)
    if None in L + [total, tax, svc, oth, disc]: return 'not_checkable', 'unparseable amount'
    L = sum(L)
    for t in TREATMENTS:                                                    # VAL-13: one treatment for both rules
        in_lines = {'added': 0, 'included': 0, 'lines_include_tax': tax, 'lines_include_tax_and_service': tax + svc}[t]
        if 'subtotal_price' in st:
            sub = norm(st['subtotal_price'])
            ok = eq(L, sub + in_lines) and eq(sub - disc + svc + oth + (0 if t == 'included' else tax), total)
        else:                                                               # no subtotal: add only what lines lack
            ok = eq(L - disc + oth + (tax if t == 'added' else 0) + (0 if t == 'lines_include_tax_and_service' else svc), total)
        if ok: return 'pass', t
    return 'fail', 'subtotal/total rule'
# VAL-09 / VAL-13 self-checks from the spec scenarios (amounts in thousands are fine for the logic)
assert check_adr2({'menu': [{'price': '10.000'}, {'price': '14.000'}], 'sub_total': {'subtotal_price': '24.000'}, 'total': {'total_price': '24.000'}}, 0) == ('pass', 'added')
assert check_adr2({'menu': [{'price': '26.400'}], 'sub_total': {'subtotal_price': '24.000', 'tax_price': '2.400'}, 'total': {'total_price': '24.000'}}, 0)[0] == 'fail'
assert check_adr2({'menu': [{'price': '24.001'}], 'sub_total': {'subtotal_price': '24.000'}, 'total': {'total_price': '24.000'}}, 0)[0] == 'fail'

for variant, tol in [('brief', 0), ('proposed', 0), ('proposed', 1), ('proposed', 100)]:
    res = [check(json.loads(r['ground_truth'])['gt_parse'], tol, variant) for r in rows]
    print(f"{variant:9} tol={tol:<4} pass={res.count('pass')} fail={res.count('fail')} not_checkable={res.count('not_checkable')}")
from collections import Counter
for tol in (0, 1):
    res = [check_adr2(json.loads(r['ground_truth'])['gt_parse'], tol) for r in rows]
    c = Counter(x for x, _ in res)
    print(f"adr2      tol={tol:<4} pass={c['pass']} fail={c['fail']} not_checkable={c['not_checkable']}  details={dict(Counter(res))}")
