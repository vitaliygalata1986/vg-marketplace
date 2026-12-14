// Adapted by VG WordPress Toolkit on 2026-12-14. Require an explicit project root, bound file reads and report static hints only.
// WordPress Contributors · GPL-2.0-or-later · https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-block-development/scripts/list_blocks.mjs

import { inspect, output } from '../../../lib/project-files.mjs';

const { files, json, report } = inspect(file => /(?:^|\/)block\.json$/.test(file));
const blocks = files.map(file => {
  const data = json(file);
  if (typeof data.name !== 'string' || !/^[a-z0-9-]+\/[a-z0-9-]+$/.test(data.name)) {
    return { file, error: 'Invalid metadata or missing block name' };
  }
  return {
    file, name: data.name, apiVersion: Number.isInteger(data.apiVersion) ? data.apiVersion : null,
    dynamic: !!data.render, viewModule: !!data.viewScriptModule, attributes: Object.keys(data.attributes ?? {}).slice(0, 50),
  };
});
output({ ...report, blocks });
