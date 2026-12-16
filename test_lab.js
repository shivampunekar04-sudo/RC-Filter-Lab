// Run with node test_lab.js. Exercise the actual script embedded in index.html.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync(__dirname + '/index.html', 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const elements = {};
for (const [, id] of html.matchAll(/id="([^"]+)"/g)) elements[id] = {};
elements.r.value = elements.c.value = '10';
elements.probe.value = '0';
elements.controls.checkValidity = () => true;
const context = {
  document: {getElementById: id => elements[id], addEventListener() {}}
};
vm.runInNewContext(script, context);

for (const high of [false, true]) {
  elements.mode.selectedIndex = Number(high);
  context.update();
  assert.equal(elements.fc.textContent, '1592 Hz');
  assert.equal(elements.gain.textContent, '-3.01 dB');
  assert.equal(elements.phase.textContent, high ? '45.0°' : '-45.0°');
  assert.equal(elements.volts.textContent, '0.7071 V');
  let previous = high ? 0 : 1;
  for (let i = -200; i <= 200; i++) {
    const x = 10 ** (i / 100);
    const {magnitude, angle} = context.response(x, high);
    const other = context.response(x, !high);
    assert.ok(high ? magnitude > previous : magnitude < previous);
    assert.ok(Math.abs(magnitude ** 2 + other.magnitude ** 2 - 1) < 1e-12);
    assert.ok(Math.abs(Math.abs(angle - other.angle) - 90) < 1e-10);
    previous = magnitude;
  }
}
elements.r.value = '20';
context.update();
assert.equal(elements.fc.textContent, '795.8 Hz');
elements.controls.checkValidity = () => false;
context.update();
assert.equal(elements.panel.hidden, true);
console.log('Passed cutoff, scaling, invalid-input and 802 sweep checks.');
