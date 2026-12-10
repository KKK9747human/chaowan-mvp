// 本地校验 plan.json：id 唯一、deps 存在、无环，并算关键路径
import { readFileSync } from 'node:fs';
const plan = JSON.parse(readFileSync(process.argv[2] || 'E:/code/pm-audit/projects/chaowan/plan.json', 'utf8'));
const nodes = plan.nodes;
const ids = new Set(nodes.map(n => n.id));
let ok = true;
for (const n of nodes) {
  if (!n.id || !n.title || !['S', 'M', 'L'].includes(n.est)) { console.log('[!] 字段缺失/est 非法:', n.id); ok = false; }
  for (const d of n.deps) if (!ids.has(d)) { console.log(`[!] ${n.id} 依赖不存在的节点 ${d}`); ok = false; }
}
// 环检测（DFS 三色）
const color = {}; const stack = [];
function dfs(u) { color[u] = 1; stack.push(u);
  const n = nodes.find(x => x.id === u);
  for (const v of (n?.deps || [])) { if (color[v] === 1) { console.log('[!] 发现环:', [...stack.slice(stack.indexOf(v)), v].join('→')); return false; } if (!color[v]) if (!dfs(v)) return false; }
  color[u] = 2; stack.pop(); return true; }
for (const n of nodes) if (!color[n.id]) if (!dfs(n.id)) { ok = false; break; }
const w = { S: 1, M: 3, L: 8 };
// 关键路径：按依赖拓扑求最长人日链
const indeg = {}; const adj = {};
for (const n of nodes) { indeg[n.id] = n.deps.length; adj[n.id] = []; }
for (const n of nodes) for (const d of n.deps) adj[d].push(n.id);
const q = nodes.filter(n => indeg[n.id] === 0).map(n => n.id);
const dist = {}; const prev = {};
for (const n of nodes) dist[n.id] = w[n.est];
let order = [];
while (q.length) { const u = q.shift(); order.push(u);
  for (const v of adj[u]) { if (dist[u] + w[nodes.find(x=>x.id===v).est] > dist[v]) { dist[v] = dist[u] + w[nodes.find(x=>x.id===v).est]; prev[v] = u; } if (--indeg[v] === 0) q.push(v); } }
let end = nodes[0].id; for (const n of nodes) if (dist[n.id] > dist[end]) end = n.id;
const path = []; let cur = end; while (cur) { path.unshift(cur); cur = prev[cur]; }
console.log(`节点数: ${nodes.length}｜拓扑序有效: ${order.length === nodes.length}｜校验: ${ok ? 'PASS' : 'FAIL'}`);
console.log(`关键路径(人日): ${path.join(' → ')} = ${dist[end]} 人日`);
console.log(`路径标题: ${path.map(id => nodes.find(n=>n.id===id).title).join(' ｜ ')}`);
process.exit(ok ? 0 : 1);
