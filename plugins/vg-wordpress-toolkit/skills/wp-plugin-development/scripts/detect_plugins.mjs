// Adapted by VG WordPress Toolkit on 2026-12-14. Require an explicit project root, bound file reads and report static hints only.
// WordPress Contributors · GPL-2.0-or-later · https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-plugin-development/scripts/detect_plugins.mjs

import { inspect, output } from '../../../lib/project-files.mjs';

const { files, read, report } = inspect(file => file.toLowerCase().endsWith('.php'));
const plugins = [];
for (const file of files) {
  const header = read(file, 8192);
  if (!/^[ \t*/#]*Plugin Name:[ \t]*\S/im.test(header)) continue;
  plugins.push({
    file,
    version: header.match(/^[ \t*/#]*Version:[ \t]*([\w.+-]+)/im)?.[1] ?? null,
    requiresPhp: header.match(/^[ \t*/#]*Requires PHP:[ \t]*([\d.]+)/im)?.[1] ?? null,
    requiresWp: header.match(/^[ \t*/#]*Requires at least:[ \t]*([\d.]+)/im)?.[1] ?? null,
  });
}
output({ ...report, plugins });
