# H5 網頁實玩：瀏覽器控制行程啟動範本（主持人、每個代理各複製一份）。把 <...> 換成實際值。
# 這個檔案要存成「剛好一個」UTF-8 BOM。
# 用法：Start-Process powershell -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-File','"<本檔完整路徑>"' -WindowStyle Hidden（路徑有空白時，內層那對雙引號不能省）
$D = '<檢測資料夾完整路徑>'
$env:CTL_PORT = '<埠，例如主持人 9444、代理 9445、9446>'
$env:CTL_PROFILE = '<登入狀態的代稱，例如 host、agent_a；不要用帳號代號>'
$env:CTL_OUT = "$D\<host 或 run_gpt 或 run_gemini>"
$env:CTL_STATE_DIR = '<放登入狀態檔的資料夾，在代理的工作資料夾之外>'
$env:CTL_PYTHON = '<裝有 Pillow、PyAV 的 python.exe 完整路徑>'
# 代理用的行程才設下面兩行；主持人的行程不要設（主持人需要 fill、eval、save、quit）。
# 同一個 CTL_PROFILE 要先以主持人模式（不設這兩行）開一次、登入並 /save、/quit，再加上這兩行重啟成代理模式；
# 登入狀態檔是照 CTL_PROFILE 分開存的，代理的 profile 沒登入過就會開出未登入的畫面。
$env:CTL_AGENT = '1'
# 只接受 https，多個主機用逗號分隔。遊戲本體若在另一個主機的頂層頁面，也要列進來
$env:CTL_ALLOW_HOST = '<測試站主機名，例如 test.example.com>'
# 畫面尺寸用產品自己的切版基準；不設就是 402×874、像素比 2
# $env:CTL_W = '402'; $env:CTL_H = '874'; $env:CTL_DSF = '2'
# 改了 CTL_DSF 時，這個代理的啟動腳本要把 WEB_DSF 設成同一個值（web.py 的 zoom 用它換算截圖像素）
# 記下這個外殼的行程編號。代理行程沒有 /quit，收尾時用 taskkill /T /PID <編號> 連同 node 一起停掉，再確認埠已關閉；
# 主持人行程直接呼叫 http://127.0.0.1:<埠>/quit。
Set-Content -Path "$D\ctl_$($env:CTL_PROFILE).pid" -Value $PID
Set-Location "$D\tools"
node web_ctl.js *> "$D\ctl_$($env:CTL_PROFILE).log"
