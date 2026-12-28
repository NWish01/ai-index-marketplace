'use strict';

const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const readJson = file => JSON.parse(fs.readFileSync(path.join(root, file), 'utf8'));
const mustExist = file => { if (!fs.existsSync(path.join(root, file))) throw new Error('Missing ' + file); };

['.agents/plugins/marketplace.json', 'plugins/ai-index/.codex-plugin/plugin.json', 'plugins/ai-index/.mcp.json', 'plugins/ai-index/skills/ai-index-use/SKILL.md'].forEach(mustExist);
const marketplace = readJson('.agents/plugins/marketplace.json');
const plugin = readJson('plugins/ai-index/.codex-plugin/plugin.json');
const mcp = readJson('plugins/ai-index/.mcp.json');
const compatibility = readJson('compatibility.json');
if (marketplace.plugins?.[0]?.name !== 'ai-index') throw new Error('Marketplace plugin name mismatch');
if (plugin.name !== 'ai-index' || plugin.version !== '0.5.0') throw new Error('Plugin metadata mismatch');
if (mcp.mcpServers?.['ai-index']?.url !== 'https://mcp.ai.357824.com/mcp') throw new Error('Remote MCP URL mismatch');
if (mcp.mcpServers['ai-index'].tool_timeout_sec !== 1200) throw new Error('Long-task timeout is not configured');
if (compatibility.plugin !== plugin.name || compatibility.plugin_version !== plugin.version) throw new Error('Compatibility metadata does not match plugin metadata');
if (compatibility.remote_mcp !== mcp.mcpServers['ai-index'].url) throw new Error('Compatibility MCP URL mismatch');
for (const skill of ['ai-index-use', 'script-breakdown', 'script-breakdown-spatial-director', 'script-to-assets', 'ai-index-production']) {
    mustExist(`plugins/ai-index/skills/${skill}/SKILL.md`);
    mustExist(`plugins/ai-index/skills/${skill}/agents/openai.yaml`);
}
const names = fs.readdirSync(path.join(root, 'plugins/ai-index/skills'));
if (new Set(names).size !== names.length) throw new Error('Duplicate skill directory');
console.log(JSON.stringify({ ok: true, plugin: plugin.name, version: plugin.version, skills: names.sort(), remote: mcp.mcpServers['ai-index'].url }));
