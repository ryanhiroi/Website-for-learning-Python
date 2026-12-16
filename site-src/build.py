"""Gộp bài giảng (lessons/lNN.txt) + dữ liệu (data/dNN.py) + khung (shell.html) thành ../index.html.

Cú pháp bài giảng (markdown rút gọn):
  @section id | Tiêu đề          -> <section> thường (big picture, prerequisites, so sánh, tóm tắt)
  @concept id | Tiêu đề          -> <article class="concept"> (hiện trên bản đồ kiến thức)
  @check                          -> tự kiểm tra nhanh; dòng "?? câu hỏi" rồi "=> đáp án"
  :::ana / :::ex / :::err / :::key / :::book / :::note  ...  :::   -> hộp màu
  ### tiêu đề nhỏ, - danh sách, 1. danh sách số, | bảng | pipe |, ```py run in="a|b"  code ```
  inline: `code`, **đậm**, *nghiêng*, [[Term|nghĩa tiếng Việt]]
"""
import html, json, re, sys, importlib.util, pathlib
from pygments import highlight
from pygments.lexers import PythonLexer, PythonConsoleLexer, TextLexer, JsonLexer
from pygments.formatters import HtmlFormatter

ROOT = pathlib.Path(__file__).parent
FMT = HtmlFormatter(nowrap=True)
RUNS = []          # mã nguồn các khối chạy được
BOX = {'ana': 'Ví dụ đời thường', 'ex': 'Ví dụ từng bước', 'err': 'Lỗi hay gặp',
       'key': 'Cần nhớ', 'book': 'Thêm từ sách Python Crash Course', 'note': 'Ghi chú'}


def esc(s):
    return html.escape(s, quote=True)


def inline(s):
    out, parts = [], re.split(r'(`[^`]+`)', s)
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p) > 1:
            out.append('<code>' + esc(p[1:-1]) + '</code>')
            continue
        p = re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]',
                   lambda m: f'<span class="term" tabindex="0" data-vi="{esc(m.group(2))}">{m.group(1)}</span>', p)
        p = re.sub(r'\[([^\]]+)\]\((#[\w-]+|https?://[^)\s]+)\)', r'<a href="\2">\1</a>', p)
        p = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', p)
        p = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', p)
        out.append(p)
    return ''.join(out)


def code_block(lang, attrs, code):
    code = code.rstrip('\n')
    if lang in ('py', 'python'):
        lexer = PythonConsoleLexer() if code.lstrip().startswith('>>>') else PythonLexer()
    elif lang == 'json':
        lexer = JsonLexer()
    else:
        lexer = TextLexer()
    body = highlight(code, lexer, FMT).rstrip('\n')
    run = ''
    if 'run' in attrs.split():
        RUNS.append(code)
        m = re.search(r'in="([^"]*)"', attrs)
        inp = esc(m.group(1)) if m else ''
        run = f' data-r="{len(RUNS) - 1}" data-in="{inp}"'
    return f'<div class="code"{run}><pre><code>{body}</code></pre></div>'


def table(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    head, body = cells[0], [r for r in cells[1:] if not all(re.fullmatch(r':?-+:?', c) for c in r)]
    cls = ' class="stack"' if len(head) > 3 else ''
    h = ''.join(f'<th>{inline(c)}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
    return f'<div class="scroll"><table{cls}><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def blocks(lines):
    """Chuyển một dãy dòng (không chứa @section/@concept) thành HTML."""
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1; continue
        if s.startswith('```'):
            m = re.match(r'```(\w*)\s*(.*)', s)
            lang, attrs = m.group(1), m.group(2)
            j = i + 1; buf = []
            while j < n and not lines[j].strip().startswith('```'):
                buf.append(lines[j]); j += 1
            out.append(code_block(lang, attrs, '\n'.join(buf)))
            i = j + 1; continue
        if s.startswith(':::') and len(s) > 3:
            kind = s[3:].split()[0]
            title = s[3 + len(kind):].strip() or BOX.get(kind, '')
            j = i + 1; buf = []; depth = 0
            while j < n:
                t = lines[j].strip()
                if t.startswith('```'):
                    # bỏ qua nội dung code khi tìm ::: đóng
                    buf.append(lines[j]); j += 1
                    while j < n and not lines[j].strip().startswith('```'):
                        buf.append(lines[j]); j += 1
                    if j < n: buf.append(lines[j]); j += 1
                    continue
                if t == ':::' and depth == 0: break
                buf.append(lines[j]); j += 1
            out.append(f'<div class="box {kind}"><h4>{inline(title)}</h4>{blocks(buf)}</div>')
            i = j + 1; continue
        if s.startswith('### '):
            out.append(f'<h3>{inline(s[4:])}</h3>'); i += 1; continue
        if s.startswith('|'):
            j = i; rows = []
            while j < n and lines[j].strip().startswith('|'):
                rows.append(lines[j]); j += 1
            out.append(table(rows)); i = j; continue
        if re.match(r'(- |\d+\. )', s):
            ordered = bool(re.match(r'\d+\. ', s))
            j = i; items = []
            while j < n and lines[j].strip() and (re.match(r'(- |\d+\. )', lines[j].strip()) or lines[j].startswith('  ')):
                t = lines[j].strip()
                if re.match(r'(- |\d+\. )', t):
                    items.append(re.sub(r'^(- |\d+\. )', '', t))
                else:
                    items[-1] += ' ' + t
                j += 1
            tag = 'ol' if ordered else 'ul'
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>')
            i = j; continue
        if s.startswith('<'):
            j = i; buf = []
            while j < n and lines[j].strip():
                buf.append(lines[j]); j += 1
            out.append('\n'.join(buf)); i = j; continue
        j = i; buf = []
        while j < n and lines[j].strip() and not re.match(r'(```|:::|### |\||- |\d+\. |<)', lines[j].strip()):
            buf.append(lines[j].strip()); j += 1
        out.append('<p>' + inline(' '.join(buf)) + '</p>')
        i = j
    return '\n'.join(out)


def lesson(text, lid):
    secs, cur = [], None
    for ln in text.split('\n'):
        m = re.match(r'@(section|concept)\s+([\w-]+)\s*\|\s*(.+)', ln)
        if m or ln.strip() == '@check':
            cur = {'kind': 'check', 'id': lid + '-check', 'title': 'Tự kiểm tra nhanh', 'lines': []} if not m else \
                  {'kind': m.group(1), 'id': lid + '-' + m.group(2), 'title': m.group(3).strip(), 'lines': []}
            secs.append(cur); continue
        if cur is not None:
            cur['lines'].append(ln)
    html_parts, concepts = [], []
    for s in secs:
        if s['kind'] == 'check':
            qs, q = [], None
            for ln in s['lines']:
                t = ln.strip()
                if t.startswith('??'):
                    q = [t[2:].strip(), []]; qs.append(q)
                elif t.startswith('=>') and q:
                    q[1].append(t[2:].strip())
                elif q and q[1]:
                    q[1].append(ln)
            body = ''.join(f'<details class="qa"><summary>{inline(a)}</summary>{blocks(b)}</details>' for a, b in qs)
            html_parts.append(f'<section class="sec check" id="{s["id"]}"><h2>{s["title"]}</h2>'
                              f'<p class="muted">Tự trả lời trong đầu trước, rồi bấm vào câu hỏi để xem đáp án.</p>{body}</section>')
            continue
        body = blocks(s['lines'])
        if s['kind'] == 'concept':
            label = html.unescape(re.sub(r'<[^>]+>', '', inline(s['title'].split(':')[0])))
            concepts.append({'id': s['id'], 'label': label})
            html_parts.append(f'<article class="concept" id="{s["id"]}"><h2>{inline(s["title"])}</h2>{body}</article>')
        else:
            html_parts.append(f'<section class="sec" id="{s["id"]}"><h2>{inline(s["title"])}</h2>{body}</section>')
    return '\n'.join(html_parts), concepts


def md(s):
    """Markdown rút gọn cho chuỗi trong dữ liệu (quiz, bài tập, cheat sheet)."""
    if not s: return ''
    return blocks(s.strip('\n').split('\n'))


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def main():
    lessons, quiz, ex, gloss, cheat = [], [], [], [], []
    for lp in sorted((ROOT / 'lessons').glob('l*.txt')):
        lid = lp.stem
        d = load(ROOT / 'data' / f'd{lid[1:]}.py')
        h, concepts = lesson(lp.read_text(encoding='utf-8'), lid)
        lessons.append({'id': lid, 'n': int(lid[1:]), 'title': d.TITLE, 'en': d.EN, 'phase': d.PHASE,
                        'pre': d.PRE, 'html': h, 'concepts': concepts})
        for k, q in enumerate(d.QUIZ):
            quiz.append({'id': f'{lid}-q{k + 1}', 'l': lid, 'q': md(q['q']),
                         'code': code_block('py', '', q['code']) if q.get('code') else '',
                         'o': [inline(o) for o in q['o']], 'a': q['a'],
                         'x': [md(x) for x in q['x']], 'ref': lid + '-' + q['ref'] if q.get('ref') else lid})
        for k, e in enumerate(d.EX):
            ex.append({'id': f'{lid}-e{k + 1}', 'l': lid, 'title': e['title'], 'kind': e['kind'],
                       'p': md(e['p']), 'start': e['start'].strip('\n') + '\n', 'sol': e['sol'].strip('\n') + '\n',
                       'hint': md(e.get('hint', '')), 'why': md(e.get('why', '')), 'tests': e['tests'],
                       'ref': lid + '-' + e['ref'] if e.get('ref') else lid})
        for g in d.GLOSS:
            gloss.append({'t': g[0], 'vi': g[1], 'd': inline(g[2]), 'l': lid, 'ref': lid + '-' + g[3] if len(g) > 3 and g[3] else lid})
        cheat.append({'l': lid, 'html': md(d.CHEAT)})
    mock = load(ROOT / 'data' / 'mock.py')
    for k, q in enumerate(mock.QUIZ):
        quiz.append({'id': f'mix-q{k + 1}', 'l': 'mix', 'q': md(q['q']),
                     'code': code_block('py', '', q['code']) if q.get('code') else '',
                     'o': [inline(o) for o in q['o']], 'a': q['a'],
                     'x': [md(x) for x in q['x']], 'ref': q['ref']})
    files = load(ROOT / 'data' / 'files.py')
    data = {'lessons': lessons, 'quiz': quiz, 'ex': ex, 'gloss': gloss, 'cheat': cheat,
            'runs': RUNS, 'files': files.FILES, 'harness': (ROOT / 'harness.py').read_text(encoding='utf-8')}
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    shell = (ROOT / 'shell.html').read_text(encoding='utf-8')
    out = shell.replace('/*DATA*/', 'const D=' + js + ';')
    (ROOT.parent / 'index.html').write_text(out, encoding='utf-8')
    print(f'{len(lessons)} bài, {len(quiz)} câu quiz, {len(ex)} bài tập, {len(gloss)} thuật ngữ, '
          f'{len(RUNS)} khối chạy thử, {len(out) // 1024} KB')


if __name__ == '__main__':
    main()
