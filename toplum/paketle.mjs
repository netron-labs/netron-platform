// Sunucusuz çalışan, paylaşılabilir tek HTML dosyası üretir.
import { readFileSync, writeFileSync } from "node:fs";
const read = path => readFileSync(new URL(path, import.meta.url), "utf8");
const output = process.argv[2] || "netron-toplum.html";
const template = read("index.html");
const sources = JSON.parse(template.match(/const sources = (\[[\s\S]*?\]);/)[1]);
const scripts = sources.map(path =>
  `<script>\n${read(path).replace(/<\/script/gi, "<\\/script")}\n</script>`);
const html = template
  .replace(/<script id="style-loader">[\s\S]*?<\/script>/, () => `<style>\n${read("stil.css")}\n</style>`)
  .replace(/<script id="script-loader">[\s\S]*?<\/script>/, () => scripts.join("\n"));
writeFileSync(output, html, { flag: "wx" });
console.log(output);
