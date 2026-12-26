'use strict';

const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const output = path.join(root, 'release-manifest.json');
const ignored = new Set(['release-manifest.json']);
function files(dir) {
    const result = [];
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
        const full = path.join(dir, entry.name);
        if (entry.isDirectory()) result.push(...files(full));
        else if (entry.isFile()) result.push(full);
    }
    return result;
}
const entries = files(root).filter(file => !ignored.has(path.relative(root, file).split(path.sep).join('/'))).map(file => {
    const hash = crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
    return { path: path.relative(root, file).split(path.sep).join('/'), bytes: fs.statSync(file).size, sha256: hash };
}).sort((a, b) => a.path.localeCompare(b.path));
const plugin = JSON.parse(fs.readFileSync(path.join(root, 'plugins/ai-index/.codex-plugin/plugin.json'), 'utf8'));
const manifest = { format: 1, plugin: plugin.name, version: plugin.version, created_at: new Date().toISOString(), files: entries };
fs.writeFileSync(output, JSON.stringify(manifest, null, 2) + '\n');
console.log(JSON.stringify({ ok: true, plugin: plugin.name, version: plugin.version, files: entries.length, output }));
