/* Run with node tools/test_learning_dashboard_render.cjs after rebuilding HTML.
 * Executes the offline renderer against a minimal DOM stub, without a browser. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, '../learning/dashboard.html'), 'utf8');
const data = html.match(/<script type="application\/json" id="study-data">([\s\S]*?)<\/script>/)[1];
const script = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].at(-1)[1];
function element() {
  return {innerHTML: '', textContent: '', value: '', hidden: false, tabIndex: 0, dataset: {},
    listeners: {}, addEventListener(type, fn) { this.listeners[type] = fn; },
    setAttribute() {}, classList: {toggle() {}}, focus() {}, select() {}, scrollIntoView() {}};
}
const elements = new Map();
const get = id => { if (!elements.has(id)) elements.set(id, element()); return elements.get(id); };
get('study-data').textContent = data;
const tabs = ['resume', 'specializations', 'paths', 'resources', 'activity'].map(tab => ({...element(), dataset: {tab}}));
const document = {getElementById: get, documentElement: {dataset: {theme: 'dark'}},
  querySelector: get, querySelectorAll: () => tabs};
const context = vm.createContext({document, localStorage: {setItem() {}}, console});
vm.runInContext(script, context);
function render(tab, domain = 'all', query = '', medium = 'all') {
  vm.runInContext(`Object.assign(state, ${JSON.stringify({tab, domain, query, medium, position: 'all'})}); render();`, context);
  return get('view').innerHTML;
}
const snapshot = JSON.parse(data);
assert.equal(snapshot.focus_bookmark_id, 'direct-proofs-practice');
assert.match(get('view').innerHTML, /Direct proofs/);
assert.match(render('resume', 'mathematics'), /Axioms of Probability/);
assert.match(render('resume', 'optics'), /15 cm/);
assert.match(render('specializations'), /Foundations of Probability and Statistics/);
assert.match(render('resources'), /class="course-sequence"/);
assert.match(render('paths'), /Calculus|calculus/);
assert.match(render('activity'), /2026|Dec|Oct/);
const ode = snapshot.bookmarks.find(b => b.id === 'mit-ode');
assert.equal(ode.reported_on, '2026-12-01');
assert.equal(ode.position_observed_on, '2026-10-31');
assert.equal(ode.activity_on, null);
const reading = snapshot.bookmarks.find(b => b.id === 'probability-local-reading');
assert.equal(reading.status, 'planned');
assert.deepEqual(reading.location, {});
assert.match(html, /Related learning repositories/);
console.log('Math renderer passed: independent streams, preserved pause/evidence dates, planned reading, grouped courses and peer navigation.');
