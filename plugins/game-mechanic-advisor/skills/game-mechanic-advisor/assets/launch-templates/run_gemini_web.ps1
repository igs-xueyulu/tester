# Gemini（Antigravity CLI，Neon）H5 網頁實玩代理啟動範本。複製到檢測資料夾的 tools\ 後，把 <...> 換成實際值。
# 這個檔案要存成「剛好一個」UTF-8 BOM。工作資料夾 run_gemini\ 裡要有：
#   rt\python\（可攜式 Python）、rt\site-packages\（pillow、av）、rt\web.py、rt\phone.py、settings.json（見同資料夾 agy-settings-web.json）、ref\（參考資料）
# 啟動前，這個代理的控制行程（run_web_ctl.ps1）要先跑起來、主持人已經登入並存好狀態。
$D = '<檢測資料夾完整路徑>'
Set-Location "$D\run_gemini"
$env:WEB_PORT = '<這個代理的控制行程埠，例如 9446>'
$env:PYTHONIOENCODING = 'utf-8'
# 控制行程改過 CTL_DSF 才需要設，值要相同
# $env:WEB_DSF = '2'
$env:PYTHONPATH = "$D\run_gemini\rt\site-packages"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
Remove-Item done.txt -ErrorAction SilentlyContinue
# 先放一個失敗值：agy 根本沒啟動成功時，done.txt 才不會寫成上一個指令的結束碼
$global:LASTEXITCODE = -1
agy --model gemini-4-neon-xhigh --effort xhigh --settings settings.json --print-timeout 0 -p "你的工作資料夾是 $D\run_gemini，web.py 指令裡的 shots/、videos/ 都相對於它。先讀 notes.md（若有）了解目前進度，再完整讀取 brief.md，然後完全照著它執行：從新手教學開始玩到第 <N> 關通關，並寫好 notes.md、videos/videos.md、fx_spec.md、report.md。終端機只允許執行 rt/python/python.exe rt/web.py 指令，每次一個，不要執行其他終端機指令，也不要使用 BypassSandbox。用繁體中文撰寫。" 2>&1 | Out-File -Encoding utf8 out1.txt
"EXIT=$LASTEXITCODE $(Get-Date -Format s)" | Out-File -Encoding utf8 done.txt
