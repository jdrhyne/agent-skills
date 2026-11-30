#!/usr/bin/env node
// arl — autoresearch-loop CLI (Claude-native port of pi-autoresearch's
// run_experiment / log_experiment tools). Dependency-free Node ESM.
//
// Ported faithfully from davebcn87/pi-autoresearch (MIT):
//   - METRIC name=value stdout contract + parser
//   - Median Absolute Deviation (MAD) confidence scoring
//   - .auto/ session layout + append-only log.jsonl
//   - git keep (commit) / discard (revert code, preserve .auto/)
//   - checks.sh backpressure after a passing benchmark
//
// Subcommands:
//   arl init   --name N --metric M --file tracked-file [--file another-file] [--unit U] [--direction lower|higher]
//   arl run    [--timeout S] [--checks-timeout S]   (runs .auto/measure.sh, then .auto/checks.sh)
//   arl log    --status keep|discard|crash|checks_failed --metric X --desc "..."
//              [--asi k=v ...] [--cost-unit U --cost N]   (appends row, scores, commits/reverts)
//   arl status                                       (baseline/best/confidence summary)

import { spawnSync } from 'node:child_process';
import { createHash, randomUUID } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync, appendFileSync, rmSync } from 'node:fs';
import path from 'node:path';

const AUTO = '.auto';
const LOG = path.join(AUTO, 'log.jsonl');
const STATE = path.join(AUTO, 'state.json');
const MEASURE = path.join(AUTO, 'measure.sh');
const CHECKS = path.join(AUTO, 'checks.sh');
const LAST = path.join(AUTO, 'last.json'); // most recent run's parsed result (so `arl log` need not re-run)
const METRIC_LINE_PREFIX = 'METRIC';
// Reserved names that must never be treated as user metrics.
const DENIED_METRIC_NAMES = new Set(['status', 'run', 'segment']);

// ---------- ported: METRIC line parsing ----------
// pi-autoresearch: new RegExp(`^${PREFIX}\\s+([\\w.µ]+)=(\\S+)\\s*$`, "gm")
function parseMetricLines(output) {
  const metrics = {};
  const regex = new RegExp(`^${METRIC_LINE_PREFIX}\\s+([\\w.µ]+)=(\\S+)\\s*$`, 'gm');
  let m;
  while ((m = regex.exec(output)) !== null) {
    const name = m[1];
    if (DENIED_METRIC_NAMES.has(name)) continue;
    const value = Number(m[2]);
    if (Number.isFinite(value)) metrics[name] = value;
  }
  return metrics;
}

// ---------- ported: MAD confidence ----------
function sortedMedian(values) {
  if (values.length === 0) return 0;
  const s = [...values].sort((a, b) => a - b);
  const mid = Math.floor(s.length / 2);
  return s.length % 2 === 0 ? (s[mid - 1] + s[mid]) / 2 : s[mid];
}
const isBetter = (v, ref, dir) => (dir === 'lower' ? v < ref : v > ref);

// Returns { confidence: number|null, color } over the current segment.
function computeConfidence(rows, segment, direction) {
  const cur = rows.filter((r) => r.segment === segment && ['keep', 'discard'].includes(r.status) && Number.isFinite(r.metric));
  if (cur.length < 3) return { confidence: null, color: 'n/a' };
  const values = cur.map((r) => r.metric);
  const median = sortedMedian(values);
  const mad = sortedMedian(values.map((v) => Math.abs(v - median)));
  if (mad === 0) return { confidence: null, color: 'n/a' };
  const baseline = cur.find(r => r.status === 'keep')?.metric ?? null;
  if (baseline === null) return { confidence: null, color: 'n/a' };
  let bestKept = null;
  for (const r of cur) {
    if (r.status === 'keep' && (bestKept === null || isBetter(r.metric, bestKept, direction))) {
      bestKept = r.metric;
    }
  }
  if (bestKept === null || bestKept === baseline) return { confidence: null, color: 'n/a' };
  const c = Math.abs(bestKept - baseline) / mad;
  const color = c >= 2.0 ? 'green' : c >= 1.0 ? 'yellow' : 'red';
  return { confidence: c, color };
}

// ---------- helpers ----------
const sh = (cmd, args, opts = {}) =>
  spawnSync(cmd, args, { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, ...opts });
const die = (msg) => { console.error(`arl: ${msg}`); process.exit(1); };
const readState = () => (existsSync(STATE) ? JSON.parse(readFileSync(STATE, 'utf8')) : null);
const readRows = () =>
  existsSync(LOG)
    ? readFileSync(LOG, 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l))
    : [];
function parseArgs(argv) {
  const a = { _: [], asi: {}, files: [] };
  for (let i = 0; i < argv.length; i++) {
    const t = argv[i];
    if (t === '--file') {
      const file = argv[++i];
      if (!file || file.startsWith('--')) die('--file requires a tracked file path');
      a.files.push(file);
    } else if (t === '--asi') { const [k, ...v] = argv[++i].split('='); a.asi[k] = v.join('='); }
    else if (t.startsWith('--')) a[t.slice(2)] = (argv[i + 1] && !argv[i + 1].startsWith('--')) ? argv[++i] : true;
    else a._.push(t);
  }
  return a;
}

// ---------- subcommands ----------
function git(...args) {
  const result = sh('git', ['--literal-pathspecs', ...args]);
  if (result.status !== 0) die(`git ${args[0]} failed: ${(result.stderr || result.error?.message || '').trim()}`);
  return result.stdout;
}

function checkScope(files) {
  if (!Array.isArray(files) || !files.length) die('initialize with --file for each tracked experiment file');
  if (git('rev-parse', '--show-prefix').trim()) die('run arl from the repository root');
  for (const file of files) {
    if (typeof file !== 'string' || !file || path.isAbsolute(file) || path.normalize(file) !== file ||
        file === '..' || file.startsWith('../') || file === '.auto' || file.startsWith('.auto/')) {
      die('use an exact repository-relative path outside .auto/');
    }
    const entry = git('ls-files', '--stage', '-z', '--', file);
    if (!/^100(644|755) [a-f0-9]+ 0\t/.test(entry) || entry.slice(entry.indexOf('\t') + 1) !== file + '\0') {
      die(`expected one tracked regular file: ${file}`);
    }
  }
  if (git('diff', '--cached', '--name-only', '--', ...files)) die('experiment files have staged changes');
}

function snapshot(state) {
  checkScope(state.files);
  const head = git('rev-parse', 'HEAD').trim();
  const delta = git('diff', '--no-ext-diff', '--no-textconv', '--binary', 'HEAD', '--', ...state.files);
  return { head, digest: createHash('sha256').update(delta).digest('hex'), changed: Boolean(delta) };
}

function cmdInit(a) {
  if (!a.name || !a.metric) die('init requires --name and --metric');
  const files = [...new Set(a.files)];
  const initial = snapshot({ files });
  if (initial.changed) die('experiment files must be clean at initialization');
  mkdirSync(AUTO, { recursive: true });
  const prev = readState();
  const segment = prev ? (prev.segment ?? 0) + 1 : 0; // re-init = new baseline segment
  const state = {
    name: a.name, metricName: a.metric, metricUnit: a.unit || '',
    direction: a.direction === 'higher' ? 'higher' : 'lower', segment, files,
  };
  writeFileSync(STATE, JSON.stringify(state, null, 2) + '\n');
  rmSync(LAST, { force: true });
  console.log(`init: "${state.name}" metric=${state.metricName}${state.metricUnit ? ' (' + state.metricUnit + ')' : ''} ${state.direction}-is-better segment=${segment}`);
}

function writeLast(obj) { writeFileSync(LAST, JSON.stringify(obj) + '\n'); }

function cmdRun(a) {
  rmSync(LAST, { force: true });
  if (!existsSync(MEASURE)) die(`missing ${MEASURE} — write the trial harness first`);
  const state = readState();
  if (!state) die('initialize the session first');
  const before = snapshot(state);
  const trial = { ...before, segment: state.segment, id: randomUUID() };
  const t0 = Date.now();
  const r = sh('bash', [MEASURE], { timeout: (Number(a.timeout) || 600) * 1000 });
  const seconds = (Date.now() - t0) / 1000;
  const out = (r.stdout || '') + (r.stderr || '');
  if (r.status !== 0) {
    console.log(`run: BENCHMARK FAILED (exit ${r.status}, ${seconds.toFixed(1)}s)`);
    console.log(out.split('\n').slice(-40).join('\n'));
    writeLast({ ...trial, ok: false, metric: null, metrics: {}, checksPassed: false, seconds, ts: new Date().toISOString() });
    console.log('\n→ arl log --status crash  (--metric not needed)');
    process.exitCode = 1;
    return;
  }
  const metrics = parseMetricLines(r.stdout || '');
  const primaryName = state.metricName;
  if (!Object.hasOwn(metrics, primaryName)) {
    writeLast({ ...trial, ok: false, metric: null, metrics, checksPassed: false, seconds });
    die(`missing finite METRIC ${primaryName}=value on stdout`);
  }
  const primary = metrics[primaryName];
  console.log(`run: ok (${seconds.toFixed(1)}s) primary ${primaryName}=${primary} metrics=${JSON.stringify(metrics)}`);
  // checks.sh backpressure (does not affect primary metric)
  let checksPassed = true;
  if (existsSync(CHECKS)) {
    const c = sh('bash', [CHECKS], { timeout: (Number(a['checks-timeout']) || 300) * 1000 });
    checksPassed = c.status === 0;
    if (!checksPassed) {
      console.log('checks: FAILED — cannot keep this result. Last 80 lines:');
      console.log(((c.stdout || '') + (c.stderr || '')).split('\n').slice(-80).join('\n'));
      writeLast({ ...trial, ok: true, metric: primary, metrics, checksPassed: false, seconds, ts: new Date().toISOString() });
      console.log('\n→ arl log --status checks_failed  (--metric not needed)');
      process.exitCode = 1;
      return;
    }
    console.log('checks: passed');
  }
  writeLast({ ...trial, ok: true, metric: primary, metrics, checksPassed, seconds, ts: new Date().toISOString() });
  console.log(`\n→ decide: arl log --status keep|discard  (measured ${primary})`);
}

function cmdLog(a) {
  const state = readState();
  if (!state) die('no state — run `arl init` first');
  const status = a.status;
  if (!['keep', 'discard', 'crash', 'checks_failed'].includes(status)) die('--status must be keep|discard|crash|checks_failed');
  const rows = readRows();
  const run = rows.length;
  const last = existsSync(LAST) ? JSON.parse(readFileSync(LAST, 'utf8')) : null;
  if (!last?.id || last.segment !== state.segment || rows.some(r => r.trialId === last.id)) die('run a fresh trial before logging');
  const current = snapshot(state);
  if (current.head !== last.head || current.digest !== last.digest) die('experiment changed since measurement; rerun the trial');
  const metric = last.metric;
  if (a.metric !== undefined && (!Number.isFinite(metric) || Number(a.metric) !== metric)) die('--metric differs from the measurement');
  const permitted = !last.ok ? ['crash'] : !last.checksPassed ? ['checks_failed'] : ['keep', 'discard'];
  if (!permitted.includes(status)) die(`trial allows status ${permitted.join(' or ')}`);
  const row = {
    run, trialId: last.id, segment: state.segment, sessionName: state.name, status,
    metric: Number.isFinite(metric) ? metric : null,
    metricName: state.metricName, unit: state.metricUnit, direction: state.direction,
    description: a.desc || '', asi: a.asi || {},
    cost: a.cost ? { unit: a['cost-unit'] || 'tokens', amount: Number(a.cost) } : null,
    ts: new Date().toISOString(), commit: null,
  };
  if (status === 'keep') {
    if (current.changed) {
      git('commit', '--only', '-m', `autoresearch #${run}: ${row.description || 'keep'} [${state.metricName}=${row.metric}]`, '--', ...state.files);
    }
    row.commit = git('rev-parse', '--short', 'HEAD').trim();
  } else if (current.changed) {
    git('restore', '--source=HEAD', '--worktree', '--', ...state.files);
  }
  appendFileSync(LOG, JSON.stringify(row) + '\n');
  const updated = readRows();
  const { confidence, color } = computeConfidence(updated, state.segment, state.direction);
  const cStr = confidence === null ? 'n/a (need 3+ runs / measurable noise)' : `${confidence.toFixed(1)}× [${color}]`;
  console.log(`log: #${run} ${status} metric=${row.metric}${state.metricUnit} ${row.commit ? '@' + row.commit : '(reverted)'}`);
  console.log(`confidence: ${cStr}  ${confidence !== null && confidence < 1.0 ? '— within noise; consider re-running before trusting' : ''}`);
}

function cmdStatus() {
  const state = readState();
  const rows = readRows();
  if (!state || rows.length === 0) { console.log('status: no experiments yet'); return; }
  const seg = rows.filter((r) => r.segment === state.segment);
  const kept = seg.filter((r) => r.status === 'keep' && Number.isFinite(r.metric));
  const baseline = kept[0]?.metric ?? null;
  let best = baseline;
  for (const r of kept) if (best === null || isBetter(r.metric, best, state.direction)) best = r.metric;
  const { confidence, color } = computeConfidence(rows, state.segment, state.direction);
  console.log(`session: ${state.name}  (segment ${state.segment}, ${seg.length} runs)`);
  console.log(`metric:  ${state.metricName} (${state.direction} better)`);
  console.log(`baseline: ${baseline}${state.metricUnit}   best: ${best}${state.metricUnit}`);
  if (baseline !== null && baseline !== 0 && best !== null && best !== baseline) {
    const pct = (((best - baseline) / baseline) * 100).toFixed(1);
    console.log(`delta:    ${pct}%`);
  }
  console.log(`confidence: ${confidence === null ? 'n/a' : confidence.toFixed(1) + '× [' + color + ']'}`);
  console.log(`kept:     ${kept.length} / ${seg.length} (including baseline)`);
}

function renderSegment(rows, title) {
  const first = rows[0];
  const accepted = rows.filter(r => r.status === 'keep' && Number.isFinite(r.metric));
  const baseline = accepted[0]?.metric ?? null;
  const kept = accepted.slice(1);
  let best = baseline;
  for (const r of kept) if (isBetter(r.metric, best, first.direction)) best = r.metric;
  const { confidence, color } = computeConfidence(rows, first.segment, first.direction);
  const u = first.unit || '';
  const pct = baseline && best !== null && best !== baseline ? (((best - baseline) / baseline) * 100).toFixed(1) + '%' : 'n/a';
  const costs = new Map();
  for (const { cost } of rows) {
    if (cost && Number.isFinite(cost.amount)) costs.set(cost.unit, (costs.get(cost.unit) || 0) + cost.amount);
  }
  const lines = [
    `# Autoresearch results — ${title}`,
    '',
    `- Metric: \`${first.metricName}\` (${first.direction} is better)`,
    `- Baseline → Best: ${baseline}${u} → ${best}${u}  (${pct})`,
    `- Confidence: ${confidence === null ? 'n/a' : confidence.toFixed(1) + '× [' + color + ']'}`,
    `- Trials: ${rows.length} (${baseline === null ? 0 : 1} baseline, ${kept.length} kept changes, ${rows.filter(r => r.status !== 'keep').length} discarded or failed)`,
    ...Array.from(costs, ([unit, amount]) => `- Total cost (${unit}): ${amount}`),
    '',
    '## Implemented improvements (kept)',
    '',
    '| # | change | metric | commit |',
    '|---|--------|--------|--------|',
    ...kept.map((r) => `| ${r.run} | ${r.description || ''} | ${r.metric}${u} | ${r.commit || ''} |`),
    '',
    '## Discarded (with reasons)',
    '',
    ...rows.filter((r) => r.status !== 'keep').map((r) => `- #${r.run} ${r.status}: ${r.description || ''}${r.asi && Object.keys(r.asi).length ? '  — ' + JSON.stringify(r.asi) : ''}`),
    '',
  ].filter((l) => l !== null);
  return lines.join('\n') + '\n';
}

function cmdFinalize() {
  const state = readState();
  const segments = new Map();
  for (const row of readRows()) {
    if (!Number.isSafeInteger(row.segment) || row.segment < 0) die('invalid segment in journal');
    if (!segments.has(row.segment)) segments.set(row.segment, []);
    segments.get(row.segment).push(row);
  }
  if (!state || !segments.has(state.segment)) die('no experiments logged for current segment');
  const dir = path.join(AUTO, 'results');
  mkdirSync(dir, { recursive: true });
  for (const [id, rows] of segments) {
    const title = rows[0].sessionName || (id === state.segment ? state.name : `segment ${id}`);
    const report = renderSegment(rows, title);
    writeFileSync(path.join(dir, `segment-${id}.md`), report);
    if (id === state.segment) writeFileSync(path.join(AUTO, 'RESULTS.md'), report);
  }
  console.log(`finalize: wrote ${segments.size} segment report(s); current segment in .auto/RESULTS.md`);
}

// ---------- dispatch ----------
const [, , cmd, ...rest] = process.argv;
const a = parseArgs(rest);
switch (cmd) {
  case 'init': cmdInit(a); break;
  case 'run': cmdRun(a); break;
  case 'log': cmdLog(a); break;
  case 'status': cmdStatus(a); break;
  case 'finalize': cmdFinalize(a); break;
  default:
    console.log('usage: arl <init|run|log|status|finalize> [opts]  (see header of scripts/arl.mjs)');
    process.exit(cmd ? 1 : 0);
}
