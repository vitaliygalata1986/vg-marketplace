[English](README.md) | [Українська](README.uk.md)

# VG Marketplace

Vitaliy Galata підтримує два незалежні плагіни Codex в одному маркетплейсі. Встановіть будь-який із них або обидва. Усі 42 скіли враховують наявні технології та інструменти проєкту.

| Плагін | Версія | Скіли | Призначення |
| --- | --- | --- | --- |
| [VG Web Toolkit](plugins/vg-web-toolkit/.codex-plugin/plugin.json) | 0.1.0 | 23 | Планування, розробка, огляд, тестування та документування вебзастосунків |
| [VG WordPress Toolkit](plugins/vg-wordpress-toolkit/.codex-plugin/plugin.json) | 0.1.0 | 19 | Розробка й супровід сайтів WordPress, плагінів і магазинів |

[Каталог скілів, умови застосування й джерела](SKILLS.uk.md) · [Ліцензії](THIRD_PARTY_NOTICES.md) · [Історія змін](CHANGELOG.md)

## Локальне встановлення

З кореня репозиторію один раз зареєструйте [маркетплейс](.agents/plugins/marketplace.json) і перегляньте плагіни. Якщо це локальне джерело вже налаштоване, пропустіть реєстрацію.

```bash
codex plugin marketplace add "$PWD"
codex plugin list --marketplace vg-marketplace --available --json
```

Виконайте команду для кожного потрібного плагіна. Потім відкрийте новий сеанс і перевірте список скілів.

```bash
codex plugin add vg-wordpress-toolkit@vg-marketplace
codex plugin add vg-web-toolkit@vg-marketplace
```

Щоб переглянути плагіни без реєстрації, скористайтеся тимчасовими параметрами сеансу з кореня репозиторію.

```bash
codex plugin list \
  -c 'marketplaces.vg-marketplace.source_type="local"' \
  -c "marketplaces.vg-marketplace.source=\"$PWD\"" \
  --marketplace vg-marketplace --available --json
```

## Оновлення

Для локального джерела оновіть робочу копію і перезапустіть Codex. Для зареєстрованого Git-джерела оновіть знімок командою `codex plugin marketplace upgrade vg-marketplace`. Якщо в кеші лишилася стара копія, перевстановіть лише потрібний плагін з оновленого джерела. Приклад для WordPress. Для Web підставте `vg-web-toolkit`.

```bash
codex plugin remove vg-wordpress-toolkit@vg-marketplace
codex plugin add vg-wordpress-toolkit@vg-marketplace
```

## Спільне використання

- Реалізуйте макет Figma як класичну PHP-тему. Для редагованих секцій використайте `wp-figma-to-theme` і `wp-classic-themes`, для аналізу дизайну `figma-design-to-code`, а для порівняння на різних екранах `playwright-verification`.
- Під’єднайте Next.js до WordPress. Застосуйте `wp-rest-api` для прав і полів відповіді, а `nextjs-best-practices` для маршрутизації та кешування клієнта.
- Дослідіть повільний каталог. Поєднайте `wp-performance` для серверних запитів і `performance` для аналізу швидкодії у браузері.

Скіли добираються за завданням і структурою проєкту. Обидва плагіни працюють без MCP. Використовуйте налаштовані Figma, Playwright, GitHub, Context7 або WordPress лише з належним доступом. За їх відсутності підійдуть локальні файли, дозволені експорти чи наявні засоби запуску. Плагіни не встановлюють залежності, не під’єднують облікові записи й не надають дозволу змінювати робочі сайти.

## VG WordPress Toolkit

WordPress, PHP, MySQL, MariaDB, HTML5, CSS3, JavaScript, REST API, ACF Free/PRO, WooCommerce, Gutenberg, Interactivity API, WP-CLI, Composer, WPCS, PHP_CodeSniffer, PHPStan, PHPUnit, Playground, wp-env.

| Категорія | Скіл | Призначення |
| --- | --- | --- |
| Архітектура | [wp-project-triage](plugins/vg-wordpress-toolkit/skills/wp-project-triage/SKILL.md) | Визначення структури WordPress і вибір відповідних скілів |
| Плагіни | [wp-plugin-development](plugins/vg-wordpress-toolkit/skills/wp-plugin-development/SKILL.md) | Власні й обов’язкові плагіни, налаштування, хуки та типи записів |
| API | [wp-rest-api](plugins/vg-wordpress-toolkit/skills/wp-rest-api/SKILL.md) | Маршрути WordPress REST, права доступу й контракти headless |
| Теми | [wp-block-themes](plugins/vg-wordpress-toolkit/skills/wp-block-themes/SKILL.md) | Блокові шаблони, редактор сайту й theme.json |
| Блоки | [wp-block-development](plugins/vg-wordpress-toolkit/skills/wp-block-development/SKILL.md) | Реєстрація, відтворення й міграції блоків Gutenberg |
| Блоки | [wp-interactivity-api](plugins/vg-wordpress-toolkit/skills/wp-interactivity-api/SKILL.md) | Директиви Interactivity API, стан і гідратація |
| Обслуговування | [wp-wpcli-and-ops](plugins/vg-wordpress-toolkit/skills/wp-wpcli-and-ops/SKILL.md) | Операції WP-CLI, multisite, cron і кеш |
| Продуктивність | [wp-performance](plugins/vg-wordpress-toolkit/skills/wp-performance/SKILL.md) | Затримки WordPress, запити, кеш і швидкодія магазину |
| Торгівля | [woocommerce-store-api](plugins/vg-wordpress-toolkit/skills/woocommerce-store-api/SKILL.md) | Контракти Store API, сесії кошика й варіації |
| Теми | [wp-classic-themes](plugins/vg-wordpress-toolkit/skills/wp-classic-themes/SKILL.md) | Класичні PHP-теми, ієрархія шаблонів, цикл і ресурси |
| Вміст | [wp-acf-development](plugins/vg-wordpress-toolkit/skills/wp-acf-development/SKILL.md) | Групи ACF, Local JSON, PHP і редаговані секції |
| PHP | [php-code-style](plugins/vg-wordpress-toolkit/skills/php-code-style/SKILL.md) | Стандарти кодування WordPress, типізація й PHPStan |
| Безпека | [wp-security](plugins/vg-wordpress-toolkit/skills/wp-security/SKILL.md) | Права WordPress, nonce, форми, AJAX і завантаження файлів |
| Тестування | [wp-testing](plugins/vg-wordpress-toolkit/skills/wp-testing/SKILL.md) | Перевірки WordPress, PHP, адмінпанелі, REST і магазину |
| Торгівля | [wp-woocommerce-development](plugins/vg-wordpress-toolkit/skills/wp-woocommerce-development/SKILL.md) | Товари, оформлення покупки, обліковий запис, замовлення, HPOS і розширення |
| Бази даних | [wp-mysql-best-practices](plugins/vg-wordpress-toolkit/skills/wp-mysql-best-practices/SKILL.md) | WP_Query, postmeta, wpdb, індекси й міграції |
| Обслуговування | [wp-migration](plugins/vg-wordpress-toolkit/skills/wp-migration/SKILL.md) | Перенесення сайтів, серіалізовані URL, резервні копії та відновлення |
| Дизайн | [wp-figma-to-theme](plugins/vg-wordpress-toolkit/skills/wp-figma-to-theme/SKILL.md) | Перетворення макетів Figma на редаговані теми WordPress |
| SEO | [wp-seo](plugins/vg-wordpress-toolkit/skills/wp-seo/SKILL.md) | Джерела метаданих, карт сайту й розмітки товарів |

## VG Web Toolkit

HTML, CSS, JavaScript, TypeScript, React, Next.js, Node.js, REST, OpenAPI, PostgreSQL, MongoDB, Git, Figma, Playwright.

| Категорія | Скіл | Призначення |
| --- | --- | --- |
| Огляд | [code-review](plugins/vg-web-toolkit/skills/code-review/SKILL.md) | Конкретні дефекти та регресії у змінах |
| Git | [commit](plugins/vg-web-toolkit/skills/commit/SKILL.md) | Локальні коміти дозволених змін |
| Тестування | [playwright-verification](plugins/vg-web-toolkit/skills/playwright-verification/SKILL.md) | Відтворення сторінок і сценаріїв користувача |
| Git | [standup](plugins/vg-web-toolkit/skills/standup/SKILL.md) | Звіт про зміни за історією Git |
| API | [openapi](plugins/vg-web-toolkit/skills/openapi/SKILL.md) | Опис і перевірка контрактів REST |
| Мова | [javascript-code-style](plugins/vg-web-toolkit/skills/javascript-code-style/SKILL.md) | Модулі JavaScript, асинхронність і помилки |
| Фреймворк | [nextjs-best-practices](plugins/vg-web-toolkit/skills/nextjs-best-practices/SKILL.md) | Маршрути, кеш, сервер і метадані Next.js |
| Дизайн | [figma-design-to-code](plugins/vg-web-toolkit/skills/figma-design-to-code/SKILL.md) | Адаптивна реалізація макетів Figma |
| Випуск | [deployment](plugins/vg-web-toolkit/skills/deployment/SKILL.md) | Готовність до розгортання на обраному хостингу |
| React | [vercel-react-best-practices](plugins/vg-web-toolkit/skills/vercel-react-best-practices/SKILL.md) | Оптимізація React і Next.js |
| Мова | [typescript-best-practices](plugins/vg-web-toolkit/skills/typescript-best-practices/SKILL.md) | Типи й межі виконання TypeScript |
| PostgreSQL | [supabase-postgres-best-practices](plugins/vg-web-toolkit/skills/supabase-postgres-best-practices/SKILL.md) | Схеми, індекси, транзакції та підключення |
| MongoDB | [mongodb-schema-design](plugins/vg-web-toolkit/skills/mongodb-schema-design/SKILL.md) | Моделі документів і зміни схем |
| MongoDB | [mongodb-query-optimizer](plugins/vg-web-toolkit/skills/mongodb-query-optimizer/SKILL.md) | Плани запитів, агрегації й індекси |
| MongoDB | [mongodb-connection](plugins/vg-web-toolkit/skills/mongodb-connection/SKILL.md) | Життєвий цикл драйвера та пули |
| API | [api-and-interface-design](plugins/vg-web-toolkit/skills/api-and-interface-design/SKILL.md) | Проєктування сумісних REST-інтерфейсів |
| Планування | [planning-and-task-breakdown](plugins/vg-web-toolkit/skills/planning-and-task-breakdown/SKILL.md) | Обсяг, залежності й критерії приймання |
| Тестування | [testing](plugins/vg-web-toolkit/skills/testing/SKILL.md) | Модульні, інтеграційні, API та E2E-тести |
| Безпека | [security-best-practices](plugins/vg-web-toolkit/skills/security-best-practices/SKILL.md) | Захисна перевірка вебзастосунків |
| Якість | [accessibility](plugins/vg-web-toolkit/skills/accessibility/SKILL.md) | Доступність інтерфейсу й WCAG |
| Якість | [seo](plugins/vg-web-toolkit/skills/seo/SKILL.md) | Технічне SEO та індексація |
| Якість | [performance](plugins/vg-web-toolkit/skills/performance/SKILL.md) | Швидкодія в браузері та Core Web Vitals |
| Документація | [documentation-and-adrs](plugins/vg-web-toolkit/skills/documentation-and-adrs/SKILL.md) | README, архітектурні рішення й інструкції |

## Структура репозиторію

```text
.agents/plugins/marketplace.json
plugins/
├── vg-web-toolkit/
│   ├── .codex-plugin/plugin.json
│   └── skills/
└── vg-wordpress-toolkit/
    ├── .codex-plugin/plugin.json
    ├── skills/
    ├── lib/
    ├── licenses/
    └── sources.json
scripts/
├── validate.py
└── test_marketplace.py
```

Кожен скіл має англомовний `SKILL.md` з назвою каталогу, описом сфери застосування та за потреби довідниками чи скриптами. Додаючи скіл, перевірте джерело й ліцензію, зафіксуйте точну ревізію, оновіть обидва каталоги й README та запустіть перевірки. Див. [пакування OpenAI](https://developers.openai.com/plugins/build/plugins) і [специфікацію Agent Skills](https://agentskills.io/specification).

## Перевірка

Для статичної перевірки потрібні Python 3.9+ і PyYAML. Node.js запускає тести допоміжних скриптів WordPress. Остання команда використовує Codex CLI з тимчасовим домашнім каталогом у репозиторії. Вона встановлює туди локальні копії, перевіряє виявлення скілів і запускає скрипти на штучних даних. Модель і реальні сайти не залучаються. За наявності PHP CLI тести також перевіряють синтаксис прикладів PHP без їх виконання.

```bash
python3 -B scripts/validate.py
TMPDIR="$PWD" python3 -B -m unittest discover -s plugins/vg-web-toolkit/skills/code-review/scripts -v
python3 -B plugins/vg-web-toolkit/skills/code-review/scripts/static_checks.py --worktree
python3 -B scripts/test_marketplace.py
python3 -B scripts/test_marketplace.py --codex
```
