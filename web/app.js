/* Application-specific glue. Replace endpoint, inputs and output as needed. */
'use strict';
const $ = NLP4J.byId;
const result = $('result'), status = $('result-status');
let busy = false;
NLP4J.initNavigation();
$('curl-example').textContent = `curl -X POST '${location.origin}/api/v1/analyze' -H 'Content-Type: application/json' -d '{"text":"今日はいい天気です。"}'`;
NLP4J.requestJSON('/api/v1/info').then(r => {
  if (!r.ok) throw Error(`HTTP ${r.status}`);
  $('version').textContent = `${r.data.name} ${r.data.version}`;
  $('server-status').textContent = r.data.status === 'ready' ? 'Ready' : String(r.data.status);
  $('server-info').textContent = NLP4J.formatJSON(r.data);
}).catch(() => { $('server-status').textContent = 'Unavailable'; });
function controls(enabled) { $('copy').disabled = !enabled; $('download').disabled = !enabled; }
function clearResult() { result.textContent = ''; controls(false); $('action-status').textContent = ''; }
$('analysis-form').addEventListener('submit', async e => {
  e.preventDefault(); if (busy) return; busy = true;
  $('execute').disabled = $('clear').disabled = true;
  clearResult(); status.className = 'small text-muted'; status.textContent = 'Processing…';
  try {
    const r = await NLP4J.requestJSON('/api/v1/analyze', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({text:$('input-text').value})});
    result.textContent = NLP4J.formatJSON(r.data); controls(true);
    status.textContent = `HTTP ${r.status} · ${r.elapsedMs.toFixed(1)} ms (round trip)`;
    status.className = r.ok ? 'small text-success' : 'small text-danger';
  } catch (e) { status.textContent = `Request failed: ${e.message}`; status.className = 'small text-danger'; }
  finally { busy = false; $('execute').disabled = $('clear').disabled = false; }
});
$('clear').addEventListener('click', () => {
  $('input-text').value = ''; clearResult(); status.className = 'small text-muted';
  status.textContent = 'Results will appear here.'; $('input-text').focus();
});
$('copy').addEventListener('click', async () => {
  try { await NLP4J.copyJSON(result.textContent); $('action-status').textContent = 'Copied JSON.'; }
  catch { $('action-status').textContent = 'Clipboard unavailable. Select the JSON and copy manually.'; }
});
$('download').addEventListener('click', () => NLP4J.downloadJSON(result.textContent, 'result.json'));
