import test from 'node:test';
import {execFileSync} from 'node:child_process';
test('R6 canonical catalogue matches validated source inputs',()=>{execFileSync(process.execPath,['scripts/build-market-catalogue-r6.mjs','--check'],{stdio:'inherit'});});
