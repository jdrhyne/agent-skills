// Exercise the conversion boundary without contacting the paid service.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const axios = require('axios');

process.env.NUTRIENT_DWS_API_KEY = 'offline-fixture';
const { generateReport } = require('../generate.js');

async function test() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'report-test-'));
  const input = path.join(dir, 'report.md');
  const output = path.join(dir, "reader's report.pdf");
  const options = { input, output };
  let calls = 0;
  let response;
  axios.post = async () => {
    calls += 1;
    if (response instanceof Error) throw response;
    return { data: Buffer.from(response) };
  };
  // Any second implementation attempting an external HTTP client must fail locally.
  process.env.PATH = dir;
  try {
    fs.writeFileSync(input, '# Report\n');
    response = new Error('simulated refusal');
    await assert.rejects(generateReport(options), /simulated refusal/);
    assert.equal(calls, 1);
    assert.equal(fs.existsSync(output), false);

    response = '<html>service error</html>';
    await assert.rejects(generateReport(options), /PDF header/);
    assert.equal(calls, 2);
    assert.equal(fs.existsSync(output), false);

    response = '%PDF-1.7\nsynthetic response';
    await generateReport(options);
    assert.equal(calls, 3);
    assert.equal(fs.readFileSync(output, 'utf8'), response);
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
}

test().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
