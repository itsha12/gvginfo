// Turns off the claude-code-remote tools (about 30k tokens per session) for one folder, by adding it to
// disabledMcpServers in ~/.claude.json (Denning's yes, 1 December). The setting is per folder, so each lane
// worktree needs it before its session starts (docs/WORKFLOW.md, "Tokens and time").
// Usage: node tools/claude_noremote.mjs <folder> [<folder> ...]   (absolute paths; forward or back slashes)
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const file = path.join(os.homedir(), '.claude.json');
const folders = process.argv.slice(2).map(f => path.resolve(f).replace(/\\/g, '/'));
if (!folders.length) { console.error('usage: node tools/claude_noremote.mjs <folder> ...'); process.exit(1); }
const j = JSON.parse(fs.readFileSync(file, 'utf8'));
j.projects ??= {};
for (const f of folders) {
  const p = (j.projects[f] ??= {});
  p.disabledMcpServers = [...new Set([...(p.disabledMcpServers ?? []), 'claude-code-remote'])];
  console.log(f, p.disabledMcpServers);
}
fs.writeFileSync(file, JSON.stringify(j, null, 2));
