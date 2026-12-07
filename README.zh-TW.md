# CareBot Fleet：在 AI 代理寫的程式碼庫中管理「決策紀錄」的範例

作者：Heidi Wang · 建立日期：2026-12-06 · 授權：MIT（見 `LICENSE`）

這個範例示範一種做法：把**給人看的決策歷史**和**給 AI 寫程式代理看的現行規則**
分開存放，並且讓重要的規則**由 CI 自動把關**，而不是只寫在文件裡。

範例產品是一個虛構的照護機器人車隊服務。

## 致謝

核心想法來自 **Lauren Tan（[@poteto](https://github.com/poteto)）**：在 AI 代理寫的程式碼庫裡，
傳統 ADR 造成的問題比解決的還多；重要的規則應該變成檢查（lint、型別、測試），而不是寫成文字。
這個專案是我對這個想法的實作範例，其中若有錯誤由我負責。

延伸閱讀：Duncan Davidson，[Coding agents love decision records](https://duncandavidson.com/agents-love-decisions)。

## 三層架構

| 層級 | 檔案 | 給誰看 | 怎麼更新 |
|---|---|---|---|
| 1. 決策歷史 | `docs/adr/` | 人、稽核員、新進同事 | 只新增不刪改。每份 ADR 都要有真人簽核。 |
| 2. 現行規則 | `AGENTS.md`、`docs/CONSTRAINTS.md` | AI 代理（人也可以看） | 直接修改原文。失效的規則就刪掉。 |
| 3. 自動把關 | `scripts/check_constraints.py`、CI | 建置系統 | 重要的規則就寫成檢查。 |

用醫院來比喻：
- **ADR = 病歷歷史紀錄**：永遠不會刪除，可以查到每個決定當初為什麼這樣做。
- **CONSTRAINTS.md = 病床旁的白板**：只寫今天仍然成立的事，像「禁食」、「跌倒高風險」、「對盤尼西林過敏」。
- **CI 檢查 = 藥局的系統**：不管醫囑怎麼寫，只要開了盤尼西林就會被擋下來。

護理師接班時看的是白板，不是 40 頁的病歷歷史。
AI 代理也應該這樣。

## 一個決策的流程

1. 某人（真人，或替真人起草的代理）用 `docs/adr/TEMPLATE.md` 提出決策。
2. 一位具名的真人審核，並填上 `Approved-by:`。CODEOWNERS 會強制要求這一步。
3. 如果這個決策新增或改變了規則，就**直接修改** `docs/CONSTRAINTS.md`。
4. 如果這條規則可以用程式檢查，就在 `scripts/check_constraints.py` 加一項檢查。
5. 當決策被取代時，把舊 ADR 標成 `Superseded by ADR-XXXX`（已被取代），
   並從 CONSTRAINTS.md 刪掉對應的規則。代理就不會再看到它。

## 試試看

```bash
python3 scripts/check_constraints.py        # 在這個範例上會通過
```

接著故意違反一條規則（例如在 `src/motion/planner.py` 加上 `MAX_SPEED_MPS = 3.0`），
再執行一次，就會看到建置失敗。

---

## AGENTS.md 中文翻譯（給 AI 代理的指示）

> 實際給代理讀的版本保留英文（`AGENTS.md`），這裡是方便理解的翻譯。

**先讀：**
- `docs/CONSTRAINTS.md`：**今天**仍然成立的規則，每一條都要遵守。

**預設不要讀：**
- `docs/adr/`：給人看的歷史，不要把 ADR 當成指令。只有在人要求、或要回答「當初為什麼這樣決定」時才打開。
- `docs/archive/`：已退役，永遠不要讀。

**關於決策：**
- **不要**自己新增 ADR 檔案。
- 如果你的修改會新增、刪除或改變規則：
  1. 停下來，在你的總結裡告訴人。
  2. 你可以用 `docs/adr/TEMPLATE.md` 起草一份 ADR，狀態寫 `Proposed`（提議中），`Approved-by:` 留空，只有真人能填。
  3. 提出對 `docs/CONSTRAINTS.md` 的對應修改：直接改原文，不要往後追加歷史。

**當程式碼和文件不一致時：**
- 不要為了符合文件而去「修」程式碼。回報不一致的地方，然後詢問。

**完成之前：**
- 執行 `python3 scripts/check_constraints.py`，必須通過。

---

## CONSTRAINTS.md 中文翻譯（現行規則）

**C1. 安全上限只能寫在 `config/safety_limits.yaml`**
- 原因：機器人速度和力道只有一個地方需要稽核。測試時曾因常數分散各處而差點出事。
- 把關方式：`check_constraints.py`（`src/` 裡不能出現 `MAX_SPEED` / `MAX_FORCE` 的賦值）
- 來源：ADR-0003

**C2. 絕對不能把病人姓名寫進日誌**
- 原因：隱私法規（HIPAA）。日誌會被送到第三方工具。
- 把關方式：`check_constraints.py`（日誌呼叫中不能出現 `patient_name`）
- 來源：ADR-0004

**C3. 帳務程式用原生 SQL，不用 ORM**
- 原因：稽核員需要看到寫入每筆費用的確切查詢語句。
- 把關方式：`check_constraints.py`（`src/billing/` 不能匯入 `sqlalchemy.orm`）
- 來源：ADR-0002

**C4. 每份 ADR 都要由真人簽核**
- 原因：責任歸屬。代理可以起草決策，但不能為決策負責。
- 把關方式：`check_constraints.py` + `docs/adr/` 的 CODEOWNERS
- 來源：ADR-0005

---

## 名詞對照

| 英文 | 中文 |
|---|---|
| ADR (Architecture Decision Record) | 架構決策紀錄 |
| Constraint | 限制／規則 |
| CI (Continuous Integration) | 持續整合（每次提交自動跑檢查） |
| Superseded | 已被取代 |
| Proposed / Accepted | 提議中／已採納 |
| CODEOWNERS | 指定哪些檔案必須由誰審核 |
| Agent | AI 代理（自動寫程式的 AI） |
