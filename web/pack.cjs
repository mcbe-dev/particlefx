const Pack = require("./pack.js"), Composer = require("./composer.js");
const Engine = require("./engine.js"), Rig = require("./rig.js");
async function main() {
  const { scene, entries, namespace, notice } = JSON.parse(require("node:fs").readFileSync(0,"utf8"));
  const catalog = new Map(entries.map(e => [e.name, e]));
  const files = Pack.build(Composer.parse(scene, catalog), catalog, namespace, notice, Composer, Engine, Rig);
  process.stdout.write(Buffer.from(await Pack.zip(files).arrayBuffer()));
}
main().catch(error => { console.error(error.message); process.exitCode = 1; });
