import builtins, contextlib, io, json, os, sys, traceback

_HINTS = {
    'NameError': 'Bạn dùng một tên (biến/hàm) chưa được định nghĩa, hoặc gõ sai chính tả, sai hoa/thường.',
    'TypeError': 'Kiểu dữ liệu không hợp với phép toán, hoặc gọi hàm sai số lượng argument.',
    'ValueError': 'Giá trị không chuyển được, ví dụ int("abc").',
    'IndexError': 'Chỉ số vượt quá độ dài list/string (nhớ: chỉ số cuối là len - 1).',
    'KeyError': 'Key này chưa có trong dictionary. Dùng .get(key, mặc_định) hoặc kiểm tra "in" trước.',
    'AttributeError': 'Object này không có attribute/method đó (ví dụ tuple không có .sort()).',
    'SyntaxError': 'Sai cú pháp: kiểm tra dấu :, dấu ngoặc, dấu nháy, hoặc dùng reserved word làm tên biến.',
    'IndentationError': 'Thụt lề sai: các dòng cùng khối phải thụt lề bằng nhau (nên dùng 4 dấu cách).',
    'ZeroDivisionError': 'Bạn đang chia cho 0.',
    'FileNotFoundError': 'Không tìm thấy file. Các file có sẵn: mbox-short.txt, romeo.txt, words.txt.',
    'EOFError': 'Chương trình gọi input() nhiều lần hơn số dữ liệu nhập được cung cấp.',
    'RecursionError': 'Hàm gọi lại chính nó quá nhiều lần.',
    'UnboundLocalError': 'Dùng biến cục bộ trước khi gán giá trị cho nó.',
}


def _fmt_err(e):
    name = type(e).__name__
    line = None
    if isinstance(e, SyntaxError) and e.filename == '<code>':
        line = e.lineno
    else:
        for fr in traceback.extract_tb(e.__traceback__):
            if fr.filename == '<code>':
                line = fr.lineno
    msg = f'{name}: {e}'
    if line:
        msg = f'Dòng {line} → {msg}'
    hint = _HINTS.get(name)
    return msg + (f'\n💡 {hint}' if hint else '')


def _write_files(files):
    for name, txt in (files or {}).items():
        with open(name, 'w', encoding='utf-8') as f:
            f.write(txt)


def run_program(code, inputs=None, files=None, echo=True):
    """Chạy code như một chương trình. Trả về (namespace, output, lỗi hoặc None)."""
    _write_files(files)
    feed = iter(inputs or [])
    out = io.StringIO()

    def fake_input(prompt=''):
        try:
            v = next(feed)
        except StopIteration:
            raise EOFError('input() được gọi nhưng không còn dữ liệu nhập') from None
        out.write(str(prompt) + (v + '\n' if echo else ''))
        return v

    g = {'__name__': '__main__', 'quit': sys.exit, 'exit': sys.exit, '_SRC': code}
    old_input = builtins.input
    builtins.input = fake_input
    err = None
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(code, '<code>', 'exec'), g)
    except SystemExit:
        pass
    except BaseException as e:  # noqa
        err = _fmt_err(e)
    finally:
        builtins.input = old_input
    return g, out.getvalue(), err


def play(code, inputs_text='', files_json='{}'):
    inputs = [x for x in inputs_text.split('|')] if inputs_text else []
    _, out, err = run_program(code, inputs, json.loads(files_json))
    return json.dumps({'out': out, 'err': err})


def grade(code, tests_json, files_json='{}'):
    tests = json.loads(tests_json)
    files = json.loads(files_json)
    results, first_out = [], None
    for t in tests:
        g, out, err = run_program(code, t.get('in', []), files)
        if first_out is None:
            first_out = (out, err)
        ok, msg = True, ''
        if err:
            ok, msg = False, err
        else:
            norm = ' '.join(out.split())
            for h in t.get('has', []):
                if ' '.join(h.split()) not in norm:
                    ok, msg = False, f'Output chưa có: {h!r}'
                    break
            if ok:
                for h in t.get('not', []):
                    if ' '.join(h.split()) in norm:
                        ok, msg = False, f'Output không được có: {h!r}'
                        break
            if ok and t.get('t'):
                g['_OUT'] = out
                buf = io.StringIO()
                try:
                    with contextlib.redirect_stdout(buf):
                        exec(t['t'], g)
                except AssertionError as e:
                    ok, msg = False, str(e) or 'Kết quả chưa đúng'
                except BaseException as e:  # noqa
                    ok, msg = False, f'{type(e).__name__}: {e}'
        results.append({'d': t['d'], 'ok': ok, 'msg': msg})
    out, err = first_out or ('', None)
    return json.dumps({'results': results, 'out': out, 'err': err})
