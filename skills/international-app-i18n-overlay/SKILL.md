---
name: international-app-i18n-overlay
description: Full incremental localization of third-party web/SPA apps (Vite/Vue/React) via runtime DOM overlay without source rebuilds, with permanent translation caching.
---

# International App i18n Overlay (100% Localization Without Rebuilding Upstream)

Use this skill when localizing a compiled web/Electron/SPA application (such as n8n) where rebuilding from upstream source is impractical and translations must survive app updates. For new apps built from scratch, use `international-i18n-app-architecture`.

## Anti-Patterns (What Never to Do)

1. **Never translate piecemeal from screenshots**: always extract 100% of string sources before translating.
2. **Never skip `<input>` / `<textarea>` before reading attributes**: check and translate `placeholder`, `title`, and `aria-label` *before* `shouldSkip(el)` blocks `.value` and child text.
3. **Never rely on `childList` alone**: frameworks mutate `placeholder` and `aria-label` after mount - observe `attributes: true` with `attributeFilter: ["placeholder", "title", "aria-label"]`.
4. **Never hammer translation APIs without pacing**: batch 35-50 lines with `>= 0.7s` delay and circuit breaker on `HTTP 429`; persist progress every 5 batches.
5. **Never trust raw machine translation for domain terms**: enforce a mandatory post-translation glossary (e.g. `execution` -> `выполнение`, never `казнь`).
6. **Never verify without restarting the host server**: production servers often cache `index.html` and `/static/*` in RAM on startup.

## 4-Stage Pipeline to 100% Coverage

1. **Full Source Inventory**:
   - Extract the i18n bundle (`@n8n/i18n` or locale JS/JSON);
   - Recursively extract schema-driven UI strings (`nodes.json`: `displayName`, `description`, `placeholder`, `hint`, nested `properties[]`, `options[].name`);
   - Collect mixed text+link fragments and `{var}` templates into regex rules.
2. **Permanent Cache + Incremental Diff (`en_prev.json` vs `en_latest.json`)**:
   - Save every translated string immediately and permanently in `ru.json`;
   - Re-translate a key only when its English source string changes (`en_prev[k] != en_latest[k]`) or is missing, never overwriting user edits.
3. **CSP-Safe Runtime Overlay**:
   - Inject `<script src=".../ru-overlay.js" nonce="{{CSP_NONCE}}">` into `index.html` (keeping `index.html.bak`);
   - Skip `<code>`, `<pre>`, `.cm-editor`, `.monaco-editor`, and input values;
   - Match exact -> lowercase -> regex rules for dynamic strings (`N items`, `X ago`, `Version Y`).
4. **Restart + Full Browser Audit**:
   - Restart the app server to flush in-memory static caches;
   - Walk every route, sidebar, modal, and node picker in a real browser (`browser` subagent) until zero English UI chrome remains.
