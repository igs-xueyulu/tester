# GPT（Codex CLI）H5 網頁實玩代理啟動範本。複製到檢測資料夾的 tools\ 後，把 <...> 換成實際值。
# 這個檔案要存成「剛好一個」UTF-8 BOM。啟動前，這個代理的控制行程（run_web_ctl.ps1）要先跑起來、主持人已經登入並存好狀態。
# 用法：Start-Process powershell -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-File','"<本檔完整路徑>"' -WindowStyle Hidden（路徑有空白時，內層那對雙引號不能省）
$D = '<檢測資料夾完整路徑>'
Set-Location "$D\run_gpt"
$env:WEB_PORT = '<這個代理的控制行程埠，例如 9445>'
$env:PYTHONIOENCODING = 'utf-8'
# 控制行程改過 CTL_DSF 才需要設，值要相同
# $env:WEB_DSF = '2'
New-Item -ItemType Directory -Force logs | Out-Null
# 先放一個失敗值：codex 根本沒啟動成功時，done.txt 才不會寫成上一個指令的結束碼
$global:LASTEXITCODE = -1
Remove-Item done.txt -ErrorAction SilentlyContinue
codex exec -C . -m gpt-6.2-astra -c model_reasoning_effort="ultra" -s workspace-write -c sandbox_workspace_write.network_access=true --skip-git-repo-check -o final.txt "先讀本資料夾的 notes.md（若有）了解目前進度，再完整讀取 brief.md，然後完全照著它執行：從新手教學開始玩到第 <N> 關通關，並寫好 notes.md、videos/videos.md、fx_spec.md、report.md。用繁體中文撰寫。操作瀏覽器一律用 <python.exe 完整路徑> ../tools/web.py <指令>，每次一個指令。" *> logs\codex_log1.txt
"EXIT=$LASTEXITCODE $(Get-Date -Format s)" | Out-File -Encoding utf8 done.txt
