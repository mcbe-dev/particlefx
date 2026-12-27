const { normalize } = require("./sdk.js");
try {
  const input = JSON.parse(require("node:fs").readFileSync(0, "utf8"));
  process.stdout.write(JSON.stringify(normalize(input)));
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
