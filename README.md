# n8n-i18n-overlay

Universal incremental localization toolkit for **n8n** (translate `n8n` UI into **any language** without rebuilding from source, with persistent caching across n8n updates).

Includes a pre-built **120,570-key Russian dictionary** (`locales/ru.json`) ready to inject in 1 second with zero network calls.

## How n8n Stores UI Strings (Architecture Findings)

1. **`@n8n/i18n/dist/index.mjs`** (`~11,320` keys): core app shell, sidebar, settings, modals, errors, and views.
2. **`n8n-nodes-base/dist/types/nodes.json`** & **`@n8n/n8n-nodes-langchain/dist/types/nodes.json`** (`~111,000` nested keys): node `displayName`, `description`, `placeholder`, `hint`, `action`, recursive `properties[]`, and `options[].name`.
3. **Vite-bundled literals & `readonly` `<input>` comboboxes**: Element Plus selects render selected values (`Days`, `Midnight`, `None`, `Stop Workflow`) in `input[readonly].value` rather than text nodes, and `document.title` updates on route navigation.
4. **CSP Nonce**: `n8n-editor-ui/dist/index.html` enforces `nonce="{{CSP_NONCE}}"`, so the runtime overlay `<script>` tag must include `nonce="{{CSP_NONCE}}"`.

## Quick Start

### 1. Russian (Instant, Offline)
```bash
python sync_n8n_i18n.py --lang ru
```
Restart `n8n` and press `Ctrl+F5` in your browser.

### 2. Any Other Language (`zh`, `hi`, `es`, `de`, `fr`, `ja`, ...)
```bash
# Optional offline neural fallback (zero HTTP 429 limits):
pip install argostranslate

python sync_n8n_i18n.py --lang es --translate
```

### 3. Updating After `npm update -g n8n`
Re-run `python sync_n8n_i18n.py --lang <code > --translate`. Only new or changed English keys (`en_prev.json` vs `en_latest.json`) are translated; existing translations are preserved permanently.

## Included AI Agent Skills

- [`skills/international-i18n-app-architecture/SKILL.md`](skills/international-i18n-app-architecture/SKILL.md) - Dual-state i18n, write-through permanent cache, resilient provider cascade with circuit breakers, and race-free debounce.
- [`skills/international-app-i18n-overlay/SKILL.md`](skills/international-app-i18n-overlay/SKILL.md) - 4-stage pipeline for 100% SPA localization without upstream rebuilds.

## Companion Project

- [n8n-tray-windows](https://github.com/MakeHorizont/n8n-tray-windows) - Multilingual Windows System Tray launcher (`ru`, `en`, `zh`, `hi`, `es`, `de`) with one-click i18n sync and double-click browser open.
