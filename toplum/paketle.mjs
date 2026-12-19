// Sunucusuz çalışan, paylaşılabilir tek HTML dosyası üretir.
import { readFileSync, writeFileSync } from "node:fs";
const read = path => readFileSync(new URL(path, import.meta.url), "utf8");
const output = process.argv[2] || "netron-toplum.html";
const html = read("index.html")
  .replace('<link rel="stylesheet" href="stil.css">', () => `<style>\n${read("stil.css")}\n</style>`)
  .replace(/<script src="([^"]+)"><\/script>/g, (_, path) =>
    `<script>\n${read(path).replace(/<\/script/gi, "<\\/script")}\n</script>`);
writeFileSync(output, html, { flag: "wx" });
console.log(output);
