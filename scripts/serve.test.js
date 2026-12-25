#!/usr/bin/env node
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { mkdtemp, writeFile, rm } from 'node:fs/promises';
import http from 'node:http';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { once } from 'node:events';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
// This directory deliberately shares the site's prefix but is outside its root.
const fixture = await mkdtemp(resolve(root, 'docs-private-test-'));
const child = spawn(process.execPath, ['scripts/serve.js', '0'], {cwd: root, stdio: ['ignore', 'pipe', 'pipe']});
try {
  await writeFile(resolve(fixture, 'private.txt'), 'private test marker');
  const port = await new Promise((done, reject) => {
    const timer = setTimeout(() => reject(new Error('server readiness timeout')), 5000);
    child.stdout.on('data', chunk => {
      const match = chunk.toString().match(/localhost:(\d+)/);
      if (match) { clearTimeout(timer); done(Number(match[1])); }
    });
    child.once('error', reject);
  });
  const request = (path) => new Promise((done, reject) => {
    const req = http.get({host: 'localhost', port, path}, res => {
      let body = ''; res.setEncoding('utf8');
      res.on('data', chunk => { body += chunk; });
      res.on('end', () => done({status: res.statusCode, body}));
    });
    req.once('error', reject);
  });
  assert.equal((await request('/index.html')).status, 200);
  assert.equal((await request('/assets/app.js')).status, 200);
  assert.equal((await request('/missing-preview-file')).status, 404);
  const sibling = fixture.slice(root.length + 1);
  for (const path of [`/..%2f${sibling}/private.txt`, `/..%2F${sibling}%2Fprivate.txt`]) {
    const result = await request(path);
    assert.equal(result.status, 403, `${path} escaped the served root`);
    assert(!result.body.includes('private test marker'));
  }
  console.log('✓ preview server serves assets and refuses encoded sibling-directory traversal');
} finally {
  child.kill();
  await once(child, 'exit');
  await rm(fixture, {recursive: true, force: true});
}
