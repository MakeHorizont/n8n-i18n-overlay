#!/usr/bin/env python3
"""Thin local Russian i18n extractor, incremental differ, and runtime DOM injector for n8n."""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

I18N_DIR = Path.home() / ".n8n" / "i18n"


def find_n8n_npm_root() -> Path:
    """Locate global n8n installation directory cross-platform."""
    candidates: list[Path] = []
    appdata = os.environ.get("APPDATA")
    if appdata:
        candidates.append(Path(appdata) / "npm" / "node_modules" / "n8n")
    try:
        out = subprocess.check_output(
            ["npm", "root", "-g"], text=True, stderr=subprocess.DEVNULL, timeout=5
        ).strip()
        if out:
            candidates.append(Path(out) / "n8n")
    except Exception:
        pass
    candidates.extend(
        [
            Path("/usr/local/lib/node_modules/n8n"),
            Path("/usr/lib/node_modules/n8n"),
        ]
    )
    for c in candidates:
        if c.is_dir():
            return c
    return candidates[0] if candidates else Path("n8n")


N8N_NPM_ROOT = find_n8n_npm_root()
N8N_I18N_MJS = N8N_NPM_ROOT / "node_modules" / "@n8n" / "i18n" / "dist" / "index.mjs"
N8N_EDITOR_DIST = N8N_NPM_ROOT / "node_modules" / "n8n-editor-ui" / "dist"

STARTER_RU = {
    "Workflows": "Процессы",
    "Credentials": "Учетные данные",
    "Executions": "Выполнения",
    "Overview": "Обзор",
    "Personal": "Личное",
    "Projects": "Проекты",
    "Templates": "Шаблоны",
    "Variables": "Переменные",
    "Insights": "Аналитика",
    "Settings": "Настройки",
    "Admin Panel": "Панель администратора",
    "Help": "Помощь",
    "Save": "Сохранить",
    "Saved": "Сохранено",
    "Publish": "Опубликовать",
    "Unpublish": "Снять с публикации",
    "Published": "Опубликован",
    "Execute workflow": "Запустить процесс",
    "Test workflow": "Тестировать процесс",
    "Test step": "Тестировать шаг",
    "Add node": "Добавить узел",
    "Search": "Поиск",
    "Cancel": "Отмена",
    "Delete": "Удалить",
    "Duplicate": "Дублировать",
    "Rename": "Переименовать",
    "Export": "Экспорт",
    "Import": "Импорт",
    "Download": "Скачать",
    "Close": "Закрыть",
    "Confirm": "Подтвердить",
    "Active": "Активен",
    "Inactive": "Неактивен",
    "Create Workflow": "Создать процесс",
    "Create Credential": "Создать доступ",
    "Instance-level MCP": "MCP уровня инстанса",
    "Enable MCP access": "Включить доступ MCP",
    "Usage and plan": "Использование и тариф",
    "Users": "Пользователи",
    "API": "API",
    "Log Streaming": "Поток логов",
    "Community nodes": "Узлы сообщества",
    "External Secrets": "Внешние секреты",
    "Environments": "Окружения",
    "Sign out": "Выйти",
    "What's new": "Что нового",
    "Documentation": "Документация",
    "Open": "Открыть",
    "Edit": "Редактировать",
    "Clear": "Очистить",
    "Refresh": "Обновить",
    "Back": "Назад",
    "Next": "Далее",
    "Done": "Готово",
    "Loading...": "Загрузка...",
    "Instance settings": "Настройки инстанса",
    "Profile & preferences": "Профиль и предпочтения",
    "People & access": "Люди и доступ",
    "Roles": "Роли",
    "Authentication": "Аутентификация",
    "Assistant": "Ассистент",
    "Agents": "Агенты",
    "Context": "Контекст",
    "Chat": "Чат",
    "Policies": "Политики",
    "External secrets": "Внешние секреты",
    "Log streaming": "Поток логов",
    "Migration report": "Отчет миграции",
    "Operations": "Операции",
    "Security": "Безопасность",
    "Integrations": "Интеграции",
    "Invite": "Пригласить",
    "Search by name or email": "Поиск по имени или email",
    "Instance role": "Роль в инстансе",
    "Last Active": "Последняя активность",
    "Disabled": "Отключено",
    "Enabled": "Включено",
    "All projects": "Все проекты",
    "Owner": "Владелец",
    "Admin": "Администратор",
    "Member": "Участник",
    "Today": "Сегодня",
    "Yesterday": "Вчера",
    "Never": "Никогда",
    "User": "Пользователь",
    "1 user": "1 пользователь",
    "Upgrade": "Улучшить тариф",
    "Preview": "Предпросмотр",
    "Name": "Название",
    "Status": "Статус",
    "Tags": "Теги",
    "History": "История",
    "Details": "Детали",
    "Filters": "Фильтры",
    "Sort by": "Сортировка",
    "Last updated": "Последнее обновление",
    "Date created": "Дата создания",
    "Add": "Добавить",
    "Remove": "Удалить",
    "Copy": "Копировать",
    "Copied": "Скопировано",
    "Test": "Тест",
    "Run": "Запустить",
    "Stop": "Остановить",
    "Pause": "Пауза",
    "Retry": "Повторить",
    "Success": "Успех",
    "Error": "Ошибка",
    "Warning": "Предупреждение",
    "Running": "Выполняется",
    "Waiting": "Ожидание",
    "Canceled": "Отменено",
    "New": "Новый",
    "Create": "Создать",
    "Update": "Обновить",
    "Apply": "Применить",
    "Reset": "Сбросить",
    "Select all": "Выбрать все",
    "Clear all": "Очистить все",
    "No data": "Нет данных",
    "Empty": "Пусто",
    "Parameters": "Параметры",
    "Options": "Опции",
    "Output": "Выход",
    "Input": "Вход",
    "Expression": "Выражение",
    "Fixed": "Фиксированное",
    "Schema": "Схема",
    "Table": "Таблица",
    "Notes": "Заметки",
    "Description": "Описание",
    "Version": "Версия",
    "General": "Общие",
    "Appearance": "Внешний вид",
    "Theme": "Тема",
    "Light": "Светлая",
    "Dark": "Темная",
    "System": "Системная",
    "When running evaluation": "При запуске оценки",
    "Run a dataset through your workflow to test performance": "Прогнать датасет через процесс для проверки точности",
    "Email Trigger (IMAP)": "Триггер Email (IMAP)",
    "Triggers the workflow when a new email is received": "Запускает процесс при получении нового письма",
    "Error Trigger": "Триггер ошибок",
    "Triggers the workflow when another workflow has an error": "Запускает процесс при ошибке в другом процессе",
    "MCP Server Trigger": "Триггер MCP-сервера",
    "Expose n8n tools as an MCP Server endpoint": "Публикует инструменты n8n как эндпоинт MCP-сервера",
    "SSE Trigger": "Триггер SSE",
    "Triggers the workflow when Server-Sent Events occur": "Запускает процесс при получении Server-Sent Events",
    "Handle events and perform actions on your n8n instance": "Обработка событий и действия в вашем инстансе n8n",
    "Batch Size": "Размер пакета",
    "Add option": "Добавить опцию",
    "to view input data": "для просмотра входных данных",
    "to view output data": "для просмотра выходных данных",
    "Search nodes...": "Поиск узлов...",
    "Loop Over Items (Split in Batches)": "Цикл по элементам (пакетами)",
    "Split data into batches and iterate over each batch": "Делит данные на пакеты и перебирает каждый",
    "Keep only items matching a condition": "Оставить только элементы по условию",
    "Route items to different branches (true/false)": "Направить элементы по веткам (истина/ложь)",
    "Compare Datasets": "Сравнить наборы данных",
    "Compare two inputs for changes": "Сравнивает два входа на изменения",
    "Execute Sub-workflow": "Выполнить подпроцесс",
    "Helpers for calling other n8n workflows. Used for designing modular, microservice-like workflows.": "Вызов других процессов n8n для модульной архитектуры.",
    "Stop and Error": "Остановить с ошибкой",
    "Throw an error in the workflow": "Выбросить ошибку в процессе",
    "Switch": "Переключатель (Switch)",
    "Route items depending on defined expression or rules": "Маршрутизация элементов по правилам или выражениям",
    "Wait": "Ожидание (Wait)",
    "Wait before continue with execution": "Пауза перед продолжением выполнения",
    "Merge": "Объединение (Merge)",
    "Merges data of multiple streams once data from both is available": "Объединяет данные из нескольких потоков",
    "Prod. executions": "Рабочие выполнения",
    "Failed prod. executions": "Ошибки рабочих выполнений",
    "No executions": "Нет выполнений",
    "Exec. ID": "ID выполнения",
    "Execution ID": "ID выполнения",
    "Settings > Migration Report": "Настройки > Отчет миграции",
    "to unlock the ability to create additional admin users": "чтобы создавать дополнительных администраторов",
    "Use your API key to control n8n programmatically. Try it in the": "Используйте API-ключ для программного управления n8n. Попробуйте в",
    ", or use the": ", или используйте",
    "if you only need to trigger workflows. You can learn more in the": "если нужно только запускать процессы. Подробнее в",
    "Control n8n programmatically using the n8n API": "Управляйте n8n программно через n8n API",
    "Add new item": "Добавить элемент",
    "Open command palette": "Открыть палитру команд",
    "Toggle sidebar": "Свернуть/развернуть панель",
    "Auto refresh": "Автообновление",
    "More actions": "Другие действия",
    "Zoom to Fit": "Вместить в экран",
    "Zoom In": "Приблизить",
    "Zoom Out": "Отдалить",
    "Tidy Up": "Выровнять узлы",
    "Open nodes panel": "Открыть панель узлов",
    "Command bar": "Командная строка",
    "Add sticky note": "Добавить заметку",
    "Open side panel": "Открыть боковую панель",
    "Pop out panel": "Вынести панель",
    "Open panel": "Открыть панель",
    "Form Title": "Заголовок формы",
    "Form Description": "Описание формы",
    "Form Elements": "Поля формы",
    "Add Form Element": "Добавить поле",
    "Respond When": "Отвечать когда",
    "Form Is Submitted": "Форма отправлена",
    "None": "Нет",
    "Trigger Rules": "Правила запуска",
    "Trigger Interval": "Интервал запуска",
    "Days": "Дни",
    "Days Between Triggers": "Дней между запусками",
    "Trigger at Hour": "Час запуска",
    "Trigger at Minute": "Минута запуска",
    "Midnight": "Полночь",
    "Build multi-step forms by adding a form page later in your workflow": "Создавайте многошаговые формы, добавляя страницы формы далее в процессе",
    "This workflow will run on the schedule you define here once you publish it.For testing, you can also trigger it manually: by going back to the canvas and clicking 'execute workflow'": "После публикации процесс будет запускаться по расписанию. Для теста его можно запустить вручную на холсте кнопкой «Выполнить процесс».",
    "Select": "Выбрать",
    "Billing": "Оплата",
    "Plan & usage": "Тариф и использование",
    "Sign-in methods": "Способы входа",
    "Single sign-on (SSO)": "Единый вход (SSO)",
    "Configure": "Настроить",
    "Requirements": "Требования",
    "Two-factor authentication": "Двухфакторная аутентификация",
    "Optional": "Необязательно",
    "Instance roles": "Роли инстанса",
    "Project roles": "Роли проекта",
    "Upgrade to Enterprise": "Перейти на Enterprise",
    "Learn more": "Подробнее",
    "e.g. Contact us": "например, Свяжитесь с нами",
    "e.g. We'll get back to you soon": "например, Мы скоро ответим",
    "Sort by last updated": "Сначала обновленные",
    "Previous page": "Предыдущая страница",
    "Next page": "Следующая страница",
    "Send logs to external endpoints of your choice. You can also write logs to a file or the console using environment variables.": "Отправляйте логи на внешние эндпоинты. Также можно писать логи в файл или консоль через переменные окружения.",
    "Sends an email using SMTP protocol": "Отправляет письмо по протоколу SMTP",
    "Post, like, and search tweets, send messages, search users, and add users to lists": "Публикация, лайки и поиск твитов, отправка сообщений, поиск пользователей и списков",
    "Edit Fields (Set)": "Редактировать поля (Set)",
    "Modify, add, or remove item fields": "Изменение, добавление или удаление полей элемента",
    "Don't Run Missed Executions": "Не запускать пропущенные выполнения",
    "Stop Workflow": "Остановить процесс",
    "Text Input": "Текстовое поле",
    "Docker becomes the only supported deployment method": "Docker становится единственным поддерживаемым способом запуска",
    "Support for running n8n via npm is removed. Move this instance to the official Docker image before you update.": "Поддержка запуска n8n через npm удалена. Перенесите инстанс на официальный Docker-образ перед обновлением.",
    "Compression node limits are lowered": "Снижены лимиты узла Compression",
    "The default maximum decompressed size goes down from 2 GiB to 256 MiB, and the default maximum number of ZIP entries goes down from 5000 to 1000. Only the defaults change. To keep the current limits, set N8N_COMPRESSION_NODE_MAX_DECOMPRESSED_SIZE_BYTES=2147483648 and N8N_COMPRESSION_NODE_MAX_ZIP_ENTRIES=5000.": "Макс. размер распаковки по умолчанию снижен с 2 ГиБ до 256 МиБ, а число записей ZIP - с 5000 до 1000. Меняются только значения по умолчанию.",
    "Task runner timeout default is reduced to 1 minute": "Таймаут Task runner по умолчанию снижен до 1 минуты",
    "The default of N8N_RUNNERS_TASK_TIMEOUT goes down from 300 seconds (5 minutes) to 60 seconds (1 minute). Only the default changes. To keep the current timeout, set N8N_RUNNERS_TASK_TIMEOUT=300 on n8n and on every external task runner.": "Таймаут N8N_RUNNERS_TASK_TIMEOUT по умолчанию снижен с 300 с (5 мин) до 60 с (1 мин). Для сохранения 300 с задайте N8N_RUNNERS_TASK_TIMEOUT=300.",
    "Unverified community packages are disabled by default": "Непроверенные пакеты сообщества отключены по умолчанию",
    "The default of N8N_UNVERIFIED_PACKAGES_ENABLED changes to false. Installed community packages that are not verified by n8n will stop loading unless the variable is explicitly set to true.": "N8N_UNVERIFIED_PACKAGES_ENABLED по умолчанию меняется на false. Непроверенные пакеты сообщества перестанут загружаться без явного true.",
    "Workflow import from URL is removed": "Импорт процесса по URL удален",
    'The "Import from URL" option in the editor is removed. Download workflows as JSON files and use "Import JSON" in the workflow menu instead.': "Опция «Import from URL» в редакторе удалена. Скачивайте процессы как JSON и используйте «Импорт JSON» в меню.",
    "Your workflows are fully compatible with version 3.0.0. You're good to go!": "Ваши процессы полностью совместимы с версией 3.0.0. Все готово к обновлению!",
    "Toggle": "Переключить",
}

OVERLAY_TEMPLATE = r"""(function () {
  const RAW = __DICT_JSON__;
  const MAP = new Map(RAW);
  const MAP_LOWER = new Map(RAW.map(([k, v]) => [k.toLowerCase(), v]));
  const SKIP_TAGS = new Set(["SCRIPT", "STYLE", "CODE", "PRE", "TEXTAREA", "INPUT", "SELECT", "OPTION"]);

  const REGEX_RULES = __REGEX_RULES__;

  function lookup(s) {
    const exact = MAP.get(s) || MAP_LOWER.get(s.toLowerCase());
    if (exact) return exact;
    for (const [re, rep] of REGEX_RULES) {
      if (re.test(s)) return s.replace(re, rep);
    }
    return null;
  }

  function shouldSkip(el) {
    if (!el || el.nodeType !== 1) return false;
    if (SKIP_TAGS.has(el.tagName)) return true;
    if (el.isContentEditable) return true;
    if (el.closest && el.closest("code, pre, .cm-editor, .monaco-editor, [data-no-i18n]")) return true;
    return false;
  }

  function translateTextNode(node) {
    const parent = node.parentElement;
    if (!parent || shouldSkip(parent)) return;
    const raw = node.nodeValue;
    if (!raw) return;
    const trimmed = raw.trim();
    if (!trimmed || trimmed.length > 420) return;
    const ru = lookup(trimmed);
    if (ru && ru !== trimmed) {
      node.nodeValue = raw.replace(trimmed, ru);
    }
  }

  function translateAttrs(el) {
    if (!el || el.nodeType !== 1 || !el.getAttribute) return;
    for (const attr of ["placeholder", "title", "aria-label"]) {
      const val = el.getAttribute(attr);
      if (val) {
        const r = lookup(val.trim());
        if (r && r !== val) el.setAttribute(attr, r);
      }
    }
    if (el.tagName === "INPUT" && el.readOnly && el.value) {
      const r = lookup(el.value.trim());
      if (r && r !== el.value) el.value = r;
    }
  }

  function translateTitle() {
    if (!document.title) return;
    const parts = document.title.split(" - ");
    if (parts.length >= 2) {
      const head = parts[0].trim();
      const ru = lookup(head);
      if (ru && ru !== head) {
        parts[0] = ru;
        const next = parts.join(" - ");
        if (document.title !== next) document.title = next;
      }
    }
  }

  function translateElement(el) {
    if (!el || el.nodeType !== 1) return;
    translateAttrs(el);
    if (shouldSkip(el)) return;
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    let n;
    while ((n = walker.nextNode())) translateTextNode(n);
    if (el.querySelectorAll) {
      for (const child of el.querySelectorAll("input, textarea, [aria-label], [title], [placeholder]")) {
        translateAttrs(child);
      }
    }
  }

  function start() {
    translateTitle();
    if (document.body) translateElement(document.body);
    const obs = new MutationObserver((muts) => {
      translateTitle();
      for (const m of muts) {
        if (m.type === "characterData" && m.target.nodeType === 3) {
          translateTextNode(m.target);
        } else if (m.type === "attributes" && m.target.nodeType === 1) {
          translateAttrs(m.target);
        } else if (m.type === "childList") {
          for (const added of m.addedNodes) {
            if (added.nodeType === 3) translateTextNode(added);
            else if (added.nodeType === 1) translateElement(added);
          }
        }
      }
    });
    obs.observe(document.documentElement, {
      childList: true,
      subtree: true,
      characterData: true,
      attributes: true,
      attributeFilter: ["placeholder", "title", "aria-label", "value"]
    });
    document.addEventListener("click", () => {
      setTimeout(() => {
        translateTitle();
        if (document.body) translateElement(document.body);
      }, 60);
    }, true);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
"""


def extract_en_messages() -> dict[str, str]:
    """Import @n8n/i18n/dist/index.mjs via Node and dump English key->string pairs."""
    if not N8N_I18N_MJS.is_file():
        raise FileNotFoundError(f"@n8n/i18n not found at {N8N_I18N_MJS}")
    I18N_DIR.mkdir(parents=True, exist_ok=True)
    tmp_out = I18N_DIR / "_extract_tmp.json"
    uri = N8N_I18N_MJS.as_uri()
    js = (
        "import fs from 'node:fs';"
        f"const m = await import({json.dumps(uri)});"
        "const msgs = m.i18nInstance?.global?.messages?.value?.en || m.i18n?.localeMessages?.en || {};"
        f"fs.writeFileSync({json.dumps(str(tmp_out))}, JSON.stringify(msgs), 'utf8');"
    )
    subprocess.run(
        ["node", "--input-type=module", "-e", js],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    raw = json.loads(tmp_out.read_text(encoding="utf-8"))
    tmp_out.unlink(missing_ok=True)
    msgs = {k: v for k, v in raw.items() if isinstance(v, str)}

    # Also extract nested UI strings recursively from local types/nodes.json
    node_json_paths = [
        N8N_NPM_ROOT
        / "node_modules"
        / "n8n-nodes-base"
        / "dist"
        / "types"
        / "nodes.json",
        N8N_NPM_ROOT
        / "node_modules"
        / "@n8n"
        / "n8n-nodes-langchain"
        / "dist"
        / "types"
        / "nodes.json",
    ]

    def walk_node_obj(obj: object, prefix: str) -> None:
        if isinstance(obj, list):
            for idx, item in enumerate(obj):
                walk_node_obj(item, f"{prefix}[{idx}]")
            return
        if not isinstance(obj, dict):
            return
        for fld in ("displayName", "description", "placeholder", "hint", "action"):
            val = obj.get(fld)
            if isinstance(val, str) and val.strip():
                msgs[f"{prefix}.{fld}"] = val.strip()
        opts = obj.get("options")
        if isinstance(opts, list):
            for idx, opt in enumerate(opts):
                if isinstance(opt, dict):
                    oname = opt.get("name")
                    if isinstance(oname, str) and oname.strip():
                        msgs[f"{prefix}.options[{idx}].name"] = oname.strip()
                    walk_node_obj(opt, f"{prefix}.options[{idx}]")
        for sub_key in ("properties", "values"):
            sub = obj.get(sub_key)
            if isinstance(sub, list):
                walk_node_obj(sub, f"{prefix}.{sub_key}")

    for np in node_json_paths:
        if not np.is_file():
            continue
        try:
            nodes = json.loads(np.read_text(encoding="utf-8"))
            if isinstance(nodes, dict):
                nodes = list(nodes.values())
            for n in nodes:
                nname = n.get("name", "") if isinstance(n, dict) else ""
                if not nname:
                    continue
                walk_node_obj(n, f"__node__.{nname}")
        except Exception:
            pass
    return msgs


def auto_translate_missing(
    en_latest: dict[str, str],
    lang_map: dict[str, str],
    lang_path: Path,
    target_lang: str = "ru",
) -> int:
    """Batch-translate missing UI strings via resilient Provider Cascade with Circuit Breaker."""
    import time
    import urllib.parse
    import urllib.request

    ru_map = lang_map
    ru_path = lang_path

    skip_exact = {
        "n8n",
        "API",
        "n8n API",
        "JSON",
        "HTTP",
        "OAuth",
        "2FA",
        "OpenTelemetry",
        "Git",
        "URL",
        "ID",
        "LDAP",
    }
    # Propagate existing translations for identical English strings (0 ms, zero API calls)
    en_to_ru = {
        en_latest[k].strip(): v
        for k, v in ru_map.items()
        if k in en_latest and isinstance(v, str) and v.strip()
    }
    for k, en_val in en_latest.items():
        s = en_val.strip()
        if k not in ru_map and s in en_to_ru:
            ru_map[k] = en_to_ru[s]

    en_to_keys: dict[str, list[str]] = {}
    for k, en_val in en_latest.items():
        s = en_val.strip()
        if (
            k in ru_map
            or not s
            or len(s) > 360
            or "{" in s
            or "\n" in s
            or s in skip_exact
        ):
            continue
        en_to_keys.setdefault(s, []).append(k)

    # Priority: core UI (@n8n/i18n, not __node__) and shorter labels first
    phrases = sorted(
        en_to_keys.keys(),
        key=lambda p: (
            1 if all(k.startswith("__node__.") for k in en_to_keys[p]) else 0,
            len(p),
        ),
    )
    if not phrases:
        return 0

    print(
        f"[INFO] Translating {len(phrases)} unique UI strings via 15-provider cascade...",
        flush=True,
    )
    translated_cnt = 0
    batch_size = 40
    providers = [
        (
            "g_at_com",
            f"https://translate.google.com/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_apis",
            f"https://translate.googleapis.com/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_de",
            f"https://translate.google.de/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_uk",
            f"https://translate.google.co.uk/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_fr",
            f"https://translate.google.fr/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_ca",
            f"https://translate.google.ca/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_es",
            f"https://translate.google.es/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_it",
            f"https://translate.google.it/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_nl",
            f"https://translate.google.nl/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_pl",
            f"https://translate.google.pl/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_au",
            f"https://translate.google.com.au/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_at_br",
            f"https://translate.google.com.br/translate_a/single?client=at&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_gtx_apis",
            f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl={target_lang}&dt=t",
        ),
        (
            "g_gtx_com",
            f"https://translate.google.com/translate_a/single?client=gtx&sl=en&tl={target_lang}&dt=t",
        ),
    ]
    cooldown_until: dict[str, float] = {name: 0.0 for name, _ in providers}
    cooldown_until["mymemory"] = 0.0
    rr_idx = 0

    def try_google_batch(batch: list[str]) -> list[str] | None:
        nonlocal rr_idx
        joined = "\n".join(batch)
        data = urllib.parse.urlencode({"q": joined}).encode("utf-8")
        now = time.time()
        for offset in range(len(providers)):
            name, url = providers[(rr_idx + offset) % len(providers)]
            if now < cooldown_until[name]:
                continue
            req = urllib.request.Request(
                url, data=data, headers={"User-Agent": "Mozilla/5.0"}
            )
            try:
                with urllib.request.urlopen(req, timeout=10) as resp:
                    parsed = json.loads(resp.read().decode("utf-8"))
                out = "".join(seg[0] for seg in parsed[0] if seg[0])
                lines = [ln.strip() for ln in out.split("\n")]
                if len(lines) == len(batch):
                    rr_idx = (rr_idx + offset + 1) % len(providers)
                    return lines
            except Exception as exc:
                if "429" in str(exc) or "503" in str(exc) or "403" in str(exc):
                    cooldown_until[name] = time.time() + 90.0
                    print(f"[WARN] {name} circuit-breaker 90s: {exc}", flush=True)
        return None

    def try_mymemory_one(text: str) -> str | None:
        if time.time() < cooldown_until["mymemory"]:
            return None
        url = (
            "https://api.mymemory.translated.net/get?q="
            + urllib.parse.quote(text)
            + f"&langpair=en|{target_lang}"
        )
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=6) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if data.get("responseStatus") == 200:
                tr = data.get("responseData", {}).get("translatedText")
                if isinstance(tr, str) and tr.strip():
                    return tr.strip()
        except Exception as exc:
            if "429" in str(exc):
                cooldown_until["mymemory"] = time.time() + 180.0
                print(f"[WARN] MyMemory circuit-breaker 180s: {exc}", flush=True)
        return None

    argos_tr = None
    try:
        import argostranslate.translate as _argos

        argos_tr = _argos
        print(
            "[INFO] Local offline fallback ready: argostranslate (en->ru)", flush=True
        )
    except Exception:
        pass

    def try_local_argos(text: str) -> str | None:
        if argos_tr is None:
            return None
        try:
            res = argos_tr.translate(text, "en", target_lang)
            if isinstance(res, str) and res.strip():
                out = res.strip()
                if target_lang == "ru":
                    out = out.replace("Казнь", "Выполнение").replace(
                        "казнь", "выполнение"
                    )
                return out
        except Exception:
            pass
        return None

    i = 0
    while i < len(phrases):
        now = time.time()
        all_online_cool = all(now < t for t in cooldown_until.values())
        if all_online_cool and argos_tr is None:
            wait_sec = max(2.0, min(cooldown_until.values()) - now + 2.0)
            ru_path.write_text(
                json.dumps(ru_map, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            print(
                f"[INFO] All providers in cooldown; sleeping {wait_sec:.0f}s ({i}/{len(phrases)})...",
                flush=True,
            )
            time.sleep(wait_sec)
            continue

        batch = phrases[i : i + batch_size]
        lines = None if all_online_cool else try_google_batch(batch)
        if lines is None and len(batch) > 1:
            lines_out: list[str] = []
            for phrase in batch:
                res = None if all_online_cool else try_google_batch([phrase])
                tr = (
                    res[0]
                    if res
                    else (try_mymemory_one(phrase) or try_local_argos(phrase))
                )
                lines_out.append(tr or "")
            for en_s, ru_s in zip(batch, lines_out):
                if ru_s:
                    for k in en_to_keys[en_s]:
                        ru_map[k] = ru_s
                        translated_cnt += 1
        elif lines is not None:
            for en_s, ru_s in zip(batch, lines):
                for k in en_to_keys[en_s]:
                    ru_map[k] = ru_s
                    translated_cnt += 1

        if (
            lines is None
            and argos_tr is None
            and all(time.time() < t for t in cooldown_until.values())
        ):
            continue

        i += batch_size
        if not all_online_cool:
            time.sleep(0.3)
        if (i // batch_size) % 10 == 0:
            ru_path.write_text(
                json.dumps(ru_map, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            print(
                f"[INFO] Progress: {min(i, len(phrases))}/{len(phrases)} phrases, ru_map={len(ru_map)}",
                flush=True,
            )

    return translated_cnt


RU_REGEX_JS = r"""[
    [/^(\d+)\s+minutes?\s+ago$/i, "$1 мин. назад"],
    [/^(\d+)\s+hours?\s+ago$/i, "$1 ч. назад"],
    [/^(\d+)\s+days?\s+ago$/i, "$1 дн. назад"],
    [/^Created\s+(.+)$/i, "Создано $1"],
    [/^Total\s+(\d+)$/i, "Всего: $1"],
    [/^(\d+)\/page$/i, "$1 / стр."],
    [/^Must be in range\s+(.+)$/i, "Диапазон: $1"],
    [/^Trigger Interval\s+(\d+)$/i, "Интервал запуска $1"],
    [/^Version\s+(.+)$/i, "Версия $1"],
    [/^(\d+)\s+workflows?$/i, "$1 процессов"],
    [/^(\d+)\s+users?$/i, "$1 польз."],
    [/^(\d+)\s+agents?$/i, "$1 агентов"],
    [/^Connected\s+(.+)\s+ago$/i, "Подключен $1 назад"],
    [/^Get ready for n8n 3\.0:\s*see which workflows need changes in\s*$/i, "Подготовьтесь к n8n 3.0: какие процессы требуют правок, смотрите в "],
    [/^No nodes connected to the ['"](.+?)['"] output of this node$/i, "Нет узлов, подключенных к выходу «$1» этого узла"],
    [/^You may not need this node\s*[-—]\s*n8n nodes automatically run once for each input item\.?\s*$/i, "Этот узел может не понадобиться - узлы n8n автоматически запускаются для каждого входного элемента. "],
    [/^Learn more in the\s*$/i, "Подробнее в "],
    [/^Use your API key to control n8n programmatically\. Try it in the\s*$/i, "Используйте API-ключ для программного управления n8n. Попробуйте в "],
    [/^,\s*or use the\s*$/i, ", или используйте "],
    [/^\s*if you only need to trigger workflows\. You can learn more in the\s*$/i, " если нужно только запускать процессы. Подробнее в "],
    [/^Actions \((\d+)\)$/i, "Действия ($1)"],
    [/^Triggers \((\d+)\)$/i, "Триггеры ($1)"],
    [/^Search (.+?) Actions\.\.\.$/i, "Поиск действий ($1)..."],
    [/^Page (\d+)$/i, "Страница $1"],
    [/^(\d+) of (\d+) compatible$/i, "$1 из $2 совместимы"],
    [/^(\d+) workflows?, (\d+) credentials?$/i, "$1 процессов, $2 учетных данных"],
    [/^(\d+) preferences?$/i, "Предпочтений: $1"],
    [/^(\d+) skills?$/i, "Навыков: $1"],
    [/^(.+?)\s+node version\s+([0-9.]+)(?:\s*·\s*\(Latest\))?$/i, "$1 - версия узла $2"],
    [/^\(Latest\)$/i, "(последняя)"],
    [/^Отобразить заметку в Flow\?$/i, "Отобразить заметку в потоке?"],
    [/^Создано\s+(\d+)\s+November$/i, "Создано $1 ноября"],
    [/^Создано\s+(\d+)\s+December$/i, "Создано $1 декабря"],
    [/^Создано\s+(\d+)\s+January$/i, "Создано $1 января"],
    [/^Создано\s+(\d+)\s+February$/i, "Создано $1 февраля"],
    [/^Создано\s+(\d+)\s+March$/i, "Создано $1 марта"],
    [/^Создано\s+(\d+)\s+April$/i, "Создано $1 апреля"],
    [/^Создано\s+(\d+)\s+May$/i, "Создано $1 мая"],
    [/^Создано\s+(\d+)\s+June$/i, "Создано $1 июня"],
    [/^Создано\s+(\d+)\s+July$/i, "Создано $1 июля"],
    [/^Создано\s+(\d+)\s+August$/i, "Создано $1 августа"],
    [/^Создано\s+(\d+)\s+September$/i, "Создано $1 сентября"],
    [/^Создано\s+(\d+)\s+October$/i, "Создано $1 октября"],
    [/^(\d+)\s+of your\s+(\d+)\s+workflows are already compatible with version\s+([0-9.]+)\.\s*(.*)$/i, "$1 из $2 ваших процессов уже совместимы с версией $3. $4"],
    [/Review the details below to understand and resolve any compatibility problems\.\s*Learn more about all breaking changes in our\s*$/i, "Изучите детали ниже для устранения проблем совместимости. Подробнее обо всех изменениях в нашей "],
    [/^Cap how many requests your public\s*$/i, "Ограничьте число запросов, которые ваши публичные "],
    [/^\s*can make with\s*$/i, " могут выполнять через "],
    [/Control n8n programmatically using the n8n API/i, "Управляйте n8n программно через n8n API"],
]"""


def sync_locales(lang: str = "ru", translate: bool = False) -> tuple[int, int, int]:
    """Diff en_prev.json vs en_latest.json, seed from repo locales/<lang>.json, and write delta_todo.json."""
    I18N_DIR.mkdir(parents=True, exist_ok=True)
    en_latest = extract_en_messages()
    en_latest_path = I18N_DIR / "en_latest.json"
    en_prev_path = I18N_DIR / "en_prev.json"
    lang_path = I18N_DIR / f"{lang}.json"
    delta_path = I18N_DIR / "delta_todo.json"

    seed_path = Path(__file__).resolve().parent / "locales" / f"{lang}.json"
    if not lang_path.is_file() and seed_path.is_file():
        shutil.copy2(seed_path, lang_path)

    en_prev = (
        json.loads(en_prev_path.read_text(encoding="utf-8"))
        if en_prev_path.is_file()
        else {}
    )
    lang_map = (
        json.loads(lang_path.read_text(encoding="utf-8")) if lang_path.is_file() else {}
    )

    added_or_changed: dict[str, str] = {}
    for k, en_val in en_latest.items():
        if k not in en_prev or en_prev[k] != en_val:
            added_or_changed[k] = en_val
            if k in en_prev and en_prev[k] != en_val:
                lang_map.pop(k, None)

    if lang == "ru":
        for k, en_val in en_latest.items():
            if k not in lang_map and en_val in STARTER_RU:
                lang_map[k] = STARTER_RU[en_val]

    if translate:
        auto_translate_missing(en_latest, lang_map, lang_path, target_lang=lang)

    untranslated = {
        k: en_val for k, en_val in added_or_changed.items() if k not in lang_map
    }

    en_latest_path.write_text(
        json.dumps(en_latest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    en_prev_path.write_text(
        json.dumps(en_latest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    lang_path.write_text(
        json.dumps(lang_map, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    delta_path.write_text(
        json.dumps(untranslated, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return len(en_latest), len(added_or_changed), len(lang_map)


def build_and_inject_overlay(lang: str = "ru") -> Path:
    """Build static/ru-overlay.js (or i18n-overlay.js) from en_latest + <lang>.json and hook index.html."""
    if not N8N_EDITOR_DIST.is_dir():
        raise FileNotFoundError(f"n8n-editor-ui dist not found at {N8N_EDITOR_DIST}")

    en_latest = json.loads((I18N_DIR / "en_latest.json").read_text(encoding="utf-8"))
    lang_map = json.loads((I18N_DIR / f"{lang}.json").read_text(encoding="utf-8"))

    pairs: dict[str, str] = dict(STARTER_RU) if lang == "ru" else {}
    for k, tr_val in lang_map.items():
        en_val = en_latest.get(k)
        if en_val and tr_val and "{" not in en_val and "{" not in tr_val:
            cleaned = tr_val.strip()
            if lang == "ru":
                cleaned = (
                    cleaned.replace("казни", "выполнения")
                    .replace("Казни", "Выполнения")
                    .replace("казнь", "выполнение")
                    .replace("Казнь", "Выполнение")
                    .replace("казней", "выполнений")
                )
            pairs[en_val.strip()] = cleaned

    static_dir = N8N_EDITOR_DIST / "static"
    static_dir.mkdir(parents=True, exist_ok=True)
    js_name = "ru-overlay.js" if lang == "ru" else f"{lang}-overlay.js"
    overlay_js = static_dir / js_name
    regex_js = RU_REGEX_JS if lang == "ru" else "[]"
    overlay_js.write_text(
        OVERLAY_TEMPLATE.replace(
            "__DICT_JSON__", json.dumps(list(pairs.items()), ensure_ascii=False)
        ).replace("__REGEX_RULES__", regex_js),
        encoding="utf-8",
    )

    index_html = N8N_EDITOR_DIST / "index.html"
    backup_html = N8N_EDITOR_DIST / "index.html.bak"
    if not backup_html.is_file():
        shutil.copy2(index_html, backup_html)

    html = index_html.read_text(encoding="utf-8")
    tag = f'<script src="/{{{{BASE_PATH}}}}/static/{js_name}" type="text/javascript" nonce="{{{{CSP_NONCE}}}}"></script>'
    anchor = '<script src="/{{BASE_PATH}}/static/base-path.js" type="text/javascript" nonce="{{CSP_NONCE}}"></script>'
    if js_name not in html:
        if anchor not in html:
            raise RuntimeError("Could not find base-path.js anchor in n8n index.html")
        html = html.replace(anchor, f"{anchor}\n\t\t{tag}", 1)
        index_html.write_text(html, encoding="utf-8")
    return overlay_js


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Universal incremental i18n injector for n8n (any language)"
    )
    parser.add_argument(
        "--lang", default="ru", help="Target ISO language code (default: ru)"
    )
    parser.add_argument(
        "--extract-only",
        action="store_true",
        help="Only extract and diff en/<lang> JSON",
    )
    parser.add_argument(
        "--translate",
        action="store_true",
        help="Auto-translate missing strings into <lang>.json",
    )
    args = parser.parse_args()
    lang = args.lang.strip().lower()

    total_en, delta_cnt, lang_cnt = sync_locales(lang=lang, translate=args.translate)
    print(
        f"[OK] n8n i18n ({lang}) synced: total_en={total_en}, delta_new_or_changed={delta_cnt}, translated={lang_cnt}"
    )
    if not args.extract_only:
        overlay = build_and_inject_overlay(lang=lang)
        print(f"[OK] Injected {overlay} into {N8N_EDITOR_DIST / 'index.html'}")
    sys.exit(0)


if __name__ == "__main__":
    main()
