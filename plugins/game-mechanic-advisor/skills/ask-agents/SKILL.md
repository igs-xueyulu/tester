---
name: ask-agents
description: 呼叫外部 AI 代理：Antigravity CLI（agy，Gemini 4 Carbon／Neon／Argon 等模型）與 Codex CLI（GPT），用來做第二意見的程式碼審查、找 BUG、設計比較或交辦工作。使用者說「請 gemini／carbon／neon／argon／antigravity／agy 檢查…」「叫 codex／GPT 看一下…」「給別的模型審」時使用。
---

# 呼叫外部代理（Antigravity CLI／Codex CLI）

2026-11-11 整理。兩支 CLI 都已安裝並登入在這台 Windows 11 上。

## 共通規則
- **預設只讀**：審查、找 BUG 一律用唯讀模式。要讓它們改檔前，先問使用者（或使用者已明說「讓它改」）。
- **提示詞用繁體中文**，要求它們用繁體中文回答。
- 審查類提示詞要寫清楚：
  - 範圍：檔案或資料夾，以及最近改了什麼。
  - 只回報能指出具體觸發情境的真 BUG。
  - 每條寫「檔案:行號、問題、觸發情境、建議修法」。
  - 不報風格或命名問題。
- **跑在背景**：一次通常要 5～20 分鐘。
  - 用 Bash `run_in_background:true` 加上 `timeout` 1600000。
  - 輸出導到 scratchpad 的 txt。
  - 跑完會收到通知，不要輪詢。
  - 預計超過 30 分鐘的工作，改用 PowerShell `Start-Process`，因為 Bash 背景工作約 30 分鐘會被砍。
- **回報前自己核對**：外部代理的結論可能是錯的，每條都要打開程式碼確認。回報時分成「確認是 BUG／誤報／待確認」，不能原文照轉。
- **安全**：
  - 不印出、也不貼進提示詞：`~/.codex/config.toml` 的憑證、`~/.gemini` 的帳號檔、任何 API 金鑰（例如 Tripo）。
  - 不叫它們上傳、發布或推送。
- 啟動後先用一句話告訴使用者：用了哪個代理、哪個模型、審什麼範圍、會在背景跑。

## Antigravity CLI（agy）
- 執行檔：`agy`（WinGet `Google.AntigravityCLI`）。
- 紀錄：`~/.gemini/antigravity-cli/log/cli-*.log`。如果出現 "You are not logged into Antigravity"，請使用者自己執行 `agy` 登入（不可以替他輸入帳密）。
- 模型（用 `agy models` 查最新清單）：
  - `gemini-4-carbon-high`：使用者說「carbon」就用這個，預設。
  - `gemini-4-carbon-medium`、`gemini-4-carbon-low`
  - `gemini-4-neon-xhigh`、`gemini-4-neon-high`、`gemini-4-neon-medium`、`gemini-4-neon-low`：使用者說「neon xhigh」就用 `gemini-4-neon-xhigh`（2026-12-02 新增）。
  - `gemini-4-argon-high`、`gemini-4-argon-medium`、`gemini-4-argon-low`
  - `gemini-3.8-flash-*`
  - 也有 claude-*、gpt-oss-*。
- 唯讀審查：
```bash
cd /d/<專案> && agy --model gemini-4-carbon-high --mode plan --print-timeout 25m \
  -p "<繁中提示詞>" > "<scratchpad>/agy-review.txt" 2>&1; echo EXIT=$?
```
- 參數：
  - `--mode plan`：唯讀。
  - `--mode accept-edits`：允許改檔，要先經使用者同意。
  - `--effort low|medium|high|xhigh|max`
  - `--add-dir <資料夾>`：額外加入可讀的目錄。
  - `--output-format json`：要結構化輸出時用。
  - `-c`：接續上一次的對話追問。
- 不要用 `--dangerously-skip-permissions`。
- **坑（2026-11-11 實測）**：背景（print）模式下，agy 若想執行終端機指令（例如 `Get-ChildItem`），會被安全監控判成 `unknown_command`，需要核准；但沒有人能核准，整輪就會結束，輸出只剩進度訊息、沒有結論，EXIT 仍是 0。
  - 預防：提示詞裡一律寫「不要執行任何終端機或 shell 指令，只用讀檔工具；最後一定要輸出最終結果」。
  - 已經發生時：用 `agy -c ... -p "直接輸出最終結果"` 接續，不必從頭讀檔。
  - 檢查方式：輸出檔只有「正在讀取…」這類行，就代表沒產出結論。
- 舊的 `gemini` 指令（Gemini CLI 0.68）只有 2.5／3.5 系列模型，沒有 Carbon，不要拿來代替。

## Codex CLI（codex）
- 版本：`codex-cli` 0.167。預設模型與推理強度寫在 `~/.codex/config.toml`（目前是 gpt-6.2-sol、ultra），**只讀取 `model` 這行，不要印出整個檔案**。
- **使用者指定（2026-12-02）：叫 GPT 一律用 GPT-6.2-Astra、推理強度 ultra**，也就是每次 `codex exec` 都加 `-m gpt-6.2-astra -c model_reasoning_effort="ultra"`。可用模型清單在 `~/.codex/models_cache.json` 的 `slug` 欄位。
- 唯讀審查：
```bash
codex exec -C "D:/<專案>" -s read-only --skip-git-repo-check \
  -o "<scratchpad>/codex-review.txt" "<繁中提示詞>" > "<scratchpad>/codex-log.txt" 2>&1; echo EXIT=$?
```
  - `-o` 只寫最後的回答，要讀的是這個檔。log 檔只在除錯時看。
  - 要換模型就加 `-m <模型>`；要調推理強度加 `-c model_reasoning_effort="high"`。
- 允許改檔（要先經使用者同意）：把 `-s read-only` 換成 `-s workspace-write`。不要用 `--dangerously-bypass-approvals-and-sandbox`。
- 專案是 git repo 時，可以用 `codex exec review` 直接審未提交的變更。

## 兩個一起用
使用者說「都叫來看」時，在同一則訊息發兩個背景 Bash，分別輸出到兩個檔案。兩邊都跑完後：
- 合併、去重。
- 標出兩邊都提到的項目（可信度較高）。
- 再逐條核對程式碼。
