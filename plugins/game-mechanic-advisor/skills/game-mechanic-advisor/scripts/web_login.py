"""主持人用：在已開到登入表單的主持人行程（web_ctl.js，沒有設 CTL_AGENT=1）上填入測試帳號並送出。
密碼從本機的帳密檔讀取，不印出、不寫進任何輸出；帳密檔不要放進代理的工作資料夾，也不要收進 skill 或版本庫。

用法：python -I web_login.py <埠> <帳號> <帳密檔> [帳號欄選擇器] [密碼欄選擇器] [送出鈕文字]
帳密檔格式：markdown 表格，帳號那一欄的右邊一欄是密碼（例如 | 帳號 | 密碼 | 或 | 帳號 | 密碼 | 備註 |）。
密碼裡面可以有空格；含直線符號時在檔案裡寫成反斜線加直線。
只有「剛好一顆」符合文字的可見按鈕被點到才算送出；找不到或有多顆時不點、以非 0 結束，請改用正確的按鈕文字再執行。
預設選擇器：帳號欄 input[type=text]、密碼欄 input[type=password]、送出鈕文字「登入」。
只用測試站自己的登入表單與使用者提供的測試帳號；第三方登入、正式站帳號一律由使用者自己處理。
"""
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

if len(sys.argv) < 4:
    sys.exit(__doc__)
port, acct, accounts = sys.argv[1], sys.argv[2], Path(sys.argv[3])
user_sel = sys.argv[4] if len(sys.argv) > 4 else "input[type=text]"
pass_sel = sys.argv[5] if len(sys.argv) > 5 else "input[type=password]"
submit = sys.argv[6] if len(sys.argv) > 6 else "登入"

pw = None
for line in accounts.read_text(encoding="utf-8").splitlines():
    s = line.strip()
    if not (s.startswith("|") and s.endswith("|") and len(s) > 1):
        continue
    # 依沒有被反斜線跳脫的直線切欄；只去掉欄位兩端的空白，保留密碼內部的字元
    cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s[1:-1])]
    if acct in cells[:-1]:
        pw = cells[cells.index(acct) + 1]
        break
if not pw:
    sys.exit("帳密檔裡找不到這個帳號，或它右邊的密碼欄是空的")


def call(cmd, body=None, **q):
    url = f"http://127.0.0.1:{port}/{cmd}?" + urllib.parse.urlencode(q)
    req = urllib.request.Request(url, data=body.encode("utf-8") if body is not None else None)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=60) as r:
        return r.read().decode("utf-8")


call("fill", sel=user_sel, value=acct)
# 密碼放在請求本文，不放在網址參數
call("fill", pw, sel=pass_sel)
js = ("const t=" + json.dumps(submit) + ";"
      "const b=[...document.querySelectorAll('button')].filter(b=>b.innerText.trim()===t&&b.offsetParent);"
      "if(b.length===1)b[0].click();return b.length")
n = call("eval", js).strip()
if n != "1":
    sys.exit(f"沒有送出：符合「{submit}」的可見按鈕有 {n} 顆（要剛好 1 顆）。帳號與密碼欄已填入，請改用正確的按鈕文字再執行，或由主持人手動點。")
print("已點下送出鈕（符合的按鈕剛好 1 顆）。接著截圖確認是否真的登入成功。")
