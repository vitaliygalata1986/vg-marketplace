// Adapted by VG WordPress Toolkit on 2026-12-14. Require an explicit project root, bound file reads and report static hints only.
// WordPress Contributors · GPL-2.0-or-later · https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-project-triage/scripts/detect_wp_project.mjs

import { inspect, output } from '../../../lib/project-files.mjs';

const { files, read, json, exists, report } = inspect(file =>
  /\.(?:php|js|tsx?|jsx|html)$/.test(file) || /(?:^|\/)(style\.css|block\.json)$/.test(file)
);
const pkg = json('package.json');
const composer = json('composer.json');
const deps = { ...pkg.dependencies, ...pkg.devDependencies };
const coreVersion = read('wp-includes/version.php').match(/\$wp_version\s*=\s*['"]([\d.a-z-]+)['"]/i)?.[1];
const themes = [];
const plugins = [];
const blocks = [];
const signals = { acf: false, acfPro: false, wooCommerce: false, interactivity: !!deps['@wordpress/interactivity'], next: !!deps.next };
let inspected = 0;

for (const file of files) {
  if (/(?:^|\/)style\.css$/.test(file)) {
    const style = read(file, 8192);
    if (!/^\s*[*\/#]*\s*Theme Name:\s*\S/im.test(style)) continue;
    const dir = file.slice(0, -'style.css'.length);
    const parent = style.match(/^[ \t*/#]*Template:[ \t]*([a-z0-9_.-]+)[ \t]*$/im)?.[1];
    const parentDir = parent && !parent.startsWith('.') && dir
      ? dir.replace(/[^/]+\/$/, '') + parent + '/' : null;
    const block = prefix => exists(prefix + 'templates/index.html') || exists(prefix + 'block-templates/index.html');
    const hasParent = parentDir && exists(parentDir + 'style.css');
    const type = block(dir) || (hasParent && block(parentDir)) ? 'block'
      : parent && !hasParent ? 'unresolved-child' : exists(dir + 'index.php') || hasParent ? 'classic' : 'unknown';
    themes.push({ file, type, child: !!parent, themeJson: exists(dir + 'theme.json') });
  } else if (/(?:^|\/)block\.json$/.test(file)) {
    blocks.push(file);
  } else {
    if (++inspected > 2500) { report.truncated = true; continue; }
    const code = read(file, 32768);
    if (file.endsWith('.php') && /^[ \t*/#]*Plugin Name:[ \t]*\S/im.test(code.slice(0, 8192))) plugins.push(file);
    if (/\b(?:get_field|acf_add_local_field_group|acf_register_block_type|acf_add_options_page)\s*\(|\bacf\/init\b|advanced-custom-fields/.test(code + ' ' + file)) signals.acf = true;
    if (/\bACF_PRO\b|advanced-custom-fields-pro\//.test(code + ' ' + file)) signals.acfPro = true;
    if (/\bwoocommerce(?:_|\/|\\|\b)|\bwc_get_(?:product|order)\s*\(/i.test(code + ' ' + file)) signals.wooCommerce = true;
    if (/data-wp-interactive|@wordpress\/interactivity|wp_interactivity_/.test(code)) signals.interactivity = true;
  }
}
if (signals.acfPro) signals.acf = true;
const php = composer.require?.php;
output({
  ...report,
  site: !!coreVersion || files.some(file => file.startsWith('wp-content/')),
  coreVersion: coreVersion ?? null,
  phpRequirement: typeof php === 'string' && /^[\d\s.*^~|><=,!+-]{1,80}$/.test(php) ? php : null,
  themes, plugins, blocks, hints: signals,
  tooling: {
    composer: exists('composer.json'), phpunit: exists('phpunit.xml') || exists('phpunit.xml.dist'),
    phpstan: exists('phpstan.neon') || exists('phpstan.neon.dist'),
    phpcs: ['phpcs.xml', '.phpcs.xml', 'phpcs.xml.dist', '.phpcs.xml.dist'].some(exists),
    wpEnv: exists('.wp-env.json') || !!deps['@wordpress/env'], wpScripts: !!deps['@wordpress/scripts'],
  },
});
