import {readFile} from 'node:fs/promises';import {analyze} from '../web/engine.mjs';
try{const f=process.argv[2];if(!f)throw Error('Usage: node app/cli.mjs INPUT');const data=await readFile(f);if(data.length>16*1024*1024)throw Error('Input too large');console.log(JSON.stringify(analyze(JSON.parse(data.toString("utf8"))),null,2))}catch(e){console.error(e.message);process.exitCode=2}
