import fs from "node:fs";
import path from "node:path";
import Ajv2020 from "ajv/dist/2020.js";
import addFormats from "ajv-formats";

const root = process.cwd();
const schemaDir = path.join(root, "schemas/v0.1");
const exampleDir = path.join(root, "examples/v0.1");
const ajv = new Ajv2020({ allErrors: true, strict: false, validateFormats: true });
addFormats(ajv);

const schemas = new Map();
for (const file of fs.readdirSync(schemaDir).filter((name) => name.endsWith(".schema.json"))) {
  const schema = JSON.parse(fs.readFileSync(path.join(schemaDir, file), "utf8"));
  ajv.addSchema(schema);
  schemas.set(file, schema);
}

const cases = [
  ["entity-volt.json", "entity-manifest.schema.json"],
  ["capability-text-transform.json", "capability-descriptor.schema.json"]
];

let failures = 0;
for (const [fixtureName, schemaName] of cases) {
  const fixture = JSON.parse(fs.readFileSync(path.join(exampleDir, fixtureName), "utf8"));
  const validate = ajv.getSchema(schemas.get(schemaName).$id);
  const valid = validate(fixture);
  if (!valid) {
    failures += 1;
    console.error("FAIL", fixtureName, validate.errors);
  } else {
    console.log("PASS", fixtureName);
  }
}

const entitySchema = schemas.get("entity-manifest.schema.json");
const entityValidator = ajv.getSchema(entitySchema.$id);
const entityFixture = JSON.parse(fs.readFileSync(path.join(exampleDir, "entity-volt.json"), "utf8"));
const unsafeEntity = structuredClone(entityFixture);
unsafeEntity.memory_policy.private_by_default = false;
if (entityValidator(unsafeEntity)) {
  failures += 1;
  console.error("FAIL negative case: public-by-default memory was accepted");
} else {
  console.log("PASS negative case: public-by-default memory rejected");
}

const capabilitySchema = schemas.get("capability-descriptor.schema.json");
const capabilityValidator = ajv.getSchema(capabilitySchema.$id);
const capabilityFixture = JSON.parse(fs.readFileSync(path.join(exampleDir, "capability-text-transform.json"), "utf8"));
const unboundedCapability = structuredClone(capabilityFixture);
delete unboundedCapability.limits.timeout_ms;
if (capabilityValidator(unboundedCapability)) {
  failures += 1;
  console.error("FAIL negative case: unbounded capability was accepted");
} else {
  console.log("PASS negative case: missing execution timeout rejected");
}

if (failures > 0) {
  console.error(`Contract validation failed: ${failures} case(s)`);
  process.exit(1);
}
console.log("All contract checks passed.");
