# Thiệp Noel Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Thiệp Noel web 1 file, gửi bạn bè qua link / mạng xã hội.
**Architecture:** Codex vẽ mockup → người dùng duyệt → crew crewAI (3 agent, LLM = `codex exec`) sinh `card.html` → kiểm tra → publish artifact.
**Tech Stack:** codex-cli 0.167, crewAI 1.15 (Python 3.11), HTML/CSS/JS thuần.
**Spec:** `docs/2026-12-16-thiep-noel-design.md`

## Global Constraints
- 1 file `card.html` tự chứa, không thư viện ngoài (trừ Google Fonts nếu cần).
- Tiếng Việt, giọng thân mật cho bạn bè.
- `?to=Tên` cá nhân hoá; có thẻ `og:title`, `og:description`.
- Không cần API key: LLM của crewAI gọi `codex exec`.

## Review Focus
1. `?to=` chứa HTML/script → phải hiển thị như text (textContent), không chạy.
2. `?to=` rỗng/thiếu → lời chào mặc định "Gửi bạn thân mến".
3. Màn hình 360px → không tràn ngang, chữ ≥16px.
4. `prefers-reduced-motion` → tắt tuyết rơi.
5. Tên có dấu tiếng Việt (`?to=Ng%E1%BB%8Dc`) → hiển thị đúng.

---

### Task 1: Codex vẽ 3 mẫu UI
**Files:** Create `mockups/index.html` (3 mẫu cạnh nhau: cổ điển đỏ–vàng, đêm xanh tuyết rơi, pastel tối giản).
- [ ] Chạy `codex exec` với brief thiết kế, sandbox ghi vào `mockups/`.
- [ ] Mở trong browser, chụp màn hình, gửi người dùng. **Dừng chờ duyệt.**

### Task 2: Crew crewAI dựng bản cuối
**Files:** Create `crew/codex_llm.py` (`class CodexLLM(BaseLLM)`, `call()` → `codex exec` stdout), `crew/run.py` (writer → developer → reviewer, sequential, output `card.html`).
- [ ] Self-check: `CodexLLM().call("Trả lời đúng 1 chữ: OK")` chứa "OK".
- [ ] `python3 crew/run.py --style <mẫu đã chọn>` → sinh `card.html`.

### Task 3: Kiểm tra & publish
- [ ] Mở `card.html` ở 360px và desktop, thử 5 dòng Review Focus.
- [ ] Publish artifact, gửi link.
