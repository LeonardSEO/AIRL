#!/usr/bin/env node
const { spawnSync } = require('node:child_process');
const script = require('node:path').resolve(__dirname, '..', 'airl.py');
const python = process.platform === 'win32' ? ['py', '-3'] : ['python3'];
const result = spawnSync(python[0], [...python.slice(1), '-I', script, ...process.argv.slice(2)], {stdio:'inherit'});
if (result.error) console.error('AIRL requires Python 3.10+ (python3 or py -3).');
process.exitCode = result.status ?? 1;
