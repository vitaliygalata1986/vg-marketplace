// Adapted by VG WordPress Toolkit on 2026-12-14 from WordPress Contributors' file walkers.
// GPL-2.0-or-later. See licenses/wordpress.txt and sources.json in the plugin.
// https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-project-triage/scripts/detect_wp_project.mjs
import fs from 'node:fs';
import path from 'node:path';

const ignored = new Set([
  'node_modules', 'vendor', 'vendor-prefixed', 'dist', 'build', 'coverage', 'uploads',
  'backups', 'cache', 'upgrade', 'wp-admin', 'wp-includes',
]);

// Only filenames relative to the explicitly selected tree leave the walker.
export function inspect(predicate) {
  const args = process.argv.slice(2);
  if (args.length !== 2 || args[0] !== '--root' || !args[1]) {
    throw new Error('Expected --root <project-directory>');
  }
  const root = fs.realpathSync(args[1]);
  if (root === path.parse(root).root || !fs.statSync(root).isDirectory()) {
    throw new Error('Select a project directory');
  }

  const report = { truncated: false, skipped: 0 };
  const files = [];
  const queue = [''];
  let visited = 0;
  outer: for (const dir of queue) {
    let entries;
    try {
      entries = fs.readdirSync(path.join(root, dir), { withFileTypes: true });
    } catch (error) {
      if (!dir) throw error;
      report.skipped++;
      continue;
    }
    for (const entry of entries) {
      if (++visited > 12000) {
        report.truncated = true;
        break outer;
      }
      if (entry.name.startsWith('.') || entry.isSymbolicLink()) continue;
      const file = dir ? dir + '/' + entry.name : entry.name;
      if (entry.isDirectory() && !ignored.has(entry.name)) {
        if (file.split('/').length <= 8) queue.push(file);
        else report.truncated = true;
      } else if (entry.isFile() && !/^wp-config.*\.php$/i.test(entry.name) && predicate(file)) {
        files.push(file);
      }
    }
  }

  function read(file, limit = 131072) {
    const target = path.resolve(root, file);
    if (!target.startsWith(root + path.sep)) return '';
    try {
      if (fs.realpathSync(target) !== target || !fs.statSync(target).isFile()) return '';
      const fd = fs.openSync(target, fs.constants.O_RDONLY | fs.constants.O_NOFOLLOW);
      try {
        const buf = Buffer.alloc(limit);
        const size = fs.readSync(fd, buf, 0, limit, 0);
        if (size === limit) report.truncated = true;
        return buf.toString('utf8', 0, size);
      } finally {
        fs.closeSync(fd);
      }
    } catch (error) {
      if (error.code !== 'ENOENT') report.skipped++;
      return '';
    }
  }

  function json(file) {
    const raw = read(file);
    if (!raw) return {};
    try {
      return JSON.parse(raw) ?? {};
    } catch {
      report.skipped++;
      return {};
    }
  }

  function exists(file) {
    const target = path.resolve(root, file);
    try {
      return target.startsWith(root + path.sep) && fs.realpathSync(target) === target && fs.statSync(target).isFile();
    } catch {
      return false;
    }
  }
  return { files, report, read, json, exists };
}

export function output(data) {
  process.stdout.write(JSON.stringify(data, null, 2) + '\n');
}
