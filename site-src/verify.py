"""Kiểm tra: lời giải mẫu qua hết test, code khởi đầu KHÔNG qua, câu quiz chk=True có đáp án khớp output thật,
khối chạy thử trong bài giảng chạy không lỗi ngoài ý muốn."""
import importlib.util, json, os, pathlib, re, sys, tempfile
ROOT = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('harness', ROOT / 'harness.py'); H = importlib.util.module_from_spec(spec); spec.loader.exec_module(H)
def load(p):
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
FILES = load(ROOT / 'data' / 'files.py').FILES
os.chdir(tempfile.mkdtemp())
only = sys.argv[1:]
bad = 0
def quizcheck(tag, q):
    global bad
    if not q.get('chk'): return
    _, out, err = H.run_program(q['code'], q.get('inp', []), FILES, echo=False)
    got = ' '.join(out.split()) if not err else re.search(r'(\w+(Error|Exception))', err).group(1)
    want = q['o'][q['a']].replace('`', '').strip()
    if got != want:
        bad += 1; print(f'  ✗ {tag}: đáp án {want!r} nhưng chạy ra {got!r}')
for dp in sorted((ROOT / 'data').glob('d*.py')):
    lid = 'l' + dp.stem[1:]
    if only and lid not in only: continue
    d = load(dp)
    print(f'== {lid}: {len(d.QUIZ)} quiz, {len(d.EX)} ex, {len(d.GLOSS)} gloss')
    for k, q in enumerate(d.QUIZ):
        assert len(q['o']) == 4 and len(q['x']) == 4, f'{lid} q{k+1} cần 4 lựa chọn + 4 giải thích'
        assert len(set(q['o'])) == 4, f'{lid} q{k+1} có lựa chọn trùng'
        quizcheck(f'{lid} q{k+1}', q)
    for k, e in enumerate(d.EX):
        r = json.loads(H.grade(e['sol'], json.dumps(e['tests']), json.dumps(FILES)))
        if not all(t['ok'] for t in r['results']):
            bad += 1; print(f'  ✗ {lid} e{k+1} lời giải KHÔNG qua:', [t for t in r['results'] if not t['ok']], r['err'])
        r2 = json.loads(H.grade(e['start'], json.dumps(e['tests']), json.dumps(FILES)))
        if all(t['ok'] for t in r2['results']):
            bad += 1; print(f'  ✗ {lid} e{k+1} code khởi đầu đã qua hết test (test quá lỏng)')
mock = load(ROOT / 'data' / 'mock.py')
if not only:
    print(f'== mock: {len(mock.QUIZ)}')
    for k, q in enumerate(mock.QUIZ):
        assert len(q['o']) == 4 and len(q['x']) == 4
        quizcheck(f'mix q{k+1}', q)
# khối chạy thử trong bài giảng
for lp in sorted((ROOT / 'lessons').glob('l*.txt')):
    if only and lp.stem not in only: continue
    txt = lp.read_text(encoding='utf-8')
    for m in re.finditer(r'```py run(?: in="([^"]*)")?\n(.*?)\n\s*```', txt, re.S):
        code = '\n'.join(l for l in m.group(2).split('\n'))
        import textwrap; code = textwrap.dedent(code)
        _, out, err = H.run_program(code, m.group(1).split('|') if m.group(1) else [], FILES)
        if err: print(f'  · {lp.stem} khối chạy thử báo lỗi (kiểm tra có cố ý không): {err.splitlines()[0]}')
print('KẾT QUẢ:', 'OK' if not bad else f'{bad} lỗi')
