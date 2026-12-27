import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const inputDirectory = process.env.MAKEFUN_INPUT_DIR || "/input";
const outputDirectory = process.env.MAKEFUN_OUTPUT_DIR || "/output";

function swapEveryPair(line) {
  const characters = Array.from(line);
  for (let index = 0; index + 1 < characters.length; index += 2) {
    const held = characters[index];
    characters[index] = characters[index + 1];
    characters[index + 1] = held;
  }
  return characters.join("");
}

function transform(text) {
  const lines = text.split("\n");
  if (lines.length && lines[lines.length - 1] === "") lines.pop();
  return lines.map(swapEveryPair).join("\n") + "\n";
}

mkdirSync(outputDirectory, { recursive: true });
const names = readdirSync(inputDirectory).sort();
for (const name of names) {
  if (!name.endsWith(".in")) continue;
  const text = readFileSync(join(inputDirectory, name), "utf8");
  const answer = transform(text);
  writeFileSync(join(outputDirectory, name.replace(/\.in$/, ".out")), answer);
}
