# GPT（Codex CLI）實玩代理啟動範本。複製到檢測資料夾的 tools\ 後，把 <...> 換成實際值。
# 這個檔案要存成「剛好一個」UTF-8 BOM（路徑或提示有中文時，少了 BOM 或重複 BOM 都會讓變數變成空值）。
# 用法：Start-Process powershell -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-File','<本檔完整路徑>' -WindowStyle Hidden
$D = '<檢測資料夾完整路徑>'
Set-Location "$D\run_gpt"
$env:PHONE_SERIAL = 'emulator-5556'
$env:GAME_PKG = '<遊戲套件名>'
Remove-Item done.txt -ErrorAction SilentlyContinue
codex exec -C . -m gpt-6.2-astra -c model_reasoning_effort="ultra" -s workspace-write -c sandbox_workspace_write.network_access=true --skip-git-repo-check -o final.txt "先讀本資料夾的 notes.md（若有）了解目前進度，再完整讀取 brief.md，然後完全照著它執行到第 <N> 關通關，並寫好 static_analysis.md、notes.md、videos/videos.md、fx_spec.md、report.md。用繁體中文撰寫。操作模擬器一律用 ../tools/py/Scripts/python.exe ../tools/phone.py。" *> logs\codex_log1.txt
"EXIT=$LASTEXITCODE $(Get-Date -Format s)" | Out-File -Encoding utf8 done.txt
