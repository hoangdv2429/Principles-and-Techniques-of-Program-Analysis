"""Phân loại một lượt trượt thành "noi" (lỗi nối test vào framework/API) hay "oracle" (assert sai giá trị kỳ vọng).

Luật, viết trước khi xem số của lần chạy mới, rút từ các lượt trượt E1 đã đọc tay (xem phan-tich-ca):
  noi     - test gán context.table (behave ghi đè mỗi bước);
          - lỗi Python khi chạy bước: AttributeError, NameError, TypeError, ImportError,
            ModuleNotFoundError, KeyError, IndexError, ValueError; bước không có định nghĩa (undefined step);
          - Java: lỗi biên dịch (COMPILATION ERROR, cannot find symbol), Exception khi chạy;
          - URL: chuỗi path bị lặp (/v2/x/v2/x); hoặc cùng path, khác thứ tự hay tập tham số
            (test gọi API thêm/bớt tham số mà kịch bản không có, ví dụ header-only=false).
  oracle  - assert trượt (ASSERT FAILED, AssertionError, AssertionFailedError) không thuộc các trường hợp trên.
  khac    - không đọc được lỗi.
Nhãn là ĐỀ XUẤT của AI (de_xuat_boi = ai), người phụ trách duyệt (duyet_boi). Trùng phạm vi Việc 4 của Hiền.
"""
import re

PY_ERR = re.compile(r"\b(AttributeError|NameError|TypeError|ImportError|ModuleNotFoundError|KeyError|"
                    r"IndexError|ValueError)\b|undefined step|You can implement step definitions")
JAVA_ERR = re.compile(r"COMPILATION ERROR|cannot find symbol|<<< ERROR!|\w+Exception:")
ASSERT = re.compile(r"ASSERT FAILED|AssertionError|AssertionFailedError|expected: ")
PAIR = re.compile(r'expected: "([^"]*)"\s*but was: "([^"]*)"|Different number of parameters, (\S+) != (\S+)')


def _url_wiring(text):
    for a, b, c, d in PAIR.findall(text):
        exp, got = (a, b) if (a or b) else (c, d)
        if "/" in exp:
            path = exp.split("?")[0]
            if got.count(path) > 1:
                return True
            qe = set(filter(None, exp.partition("?")[2].split("&")))
            qg = set(filter(None, got.partition("?")[2].split("&")))
            if path == got.split("?")[0] and (qe == qg or qe < qg or qg < qe):
                return True
    return False


def classify(code, stdout_tail, per_step=None):
    """Trả về (nhan, ly_do)."""
    text = (stdout_tail or "") + "\n" + "\n".join(str((s or {}).get("error") or "") for s in (per_step or []))
    if re.search(r"context\.table\s*=(?!=)", code or ""):
        return "noi", "gán context.table (behave ghi đè mỗi bước)"
    m = PY_ERR.search(text)
    if m:
        return "noi", f"lỗi Python khi chạy bước: {m.group(0)}"
    if _url_wiring(text):
        return "noi", "URL lặp path hoặc khác thứ tự tham số"
    m = JAVA_ERR.search(text)
    if m and not ASSERT.search(text):
        return "noi", f"lỗi biên dịch/exception Java: {m.group(0)}"
    if ASSERT.search(text):
        return "oracle", "assert trượt, không có dấu hiệu lỗi nối"
    return "khac", "không đọc được lỗi"
