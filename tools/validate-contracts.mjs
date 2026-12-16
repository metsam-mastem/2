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
  ["capability-text-transform.json", "capability-descriptor.schema.json"],
  ["realm-invitation.json", "realm-invitation.schema.json"],
  ["task-envelope.json", "task-envelope.schema.json"],
  ["task-result.json", "task-result.schema.json"],
  ["device-simulator.json", "device-descriptor.schema.json"],
  ["authorization-grant.json", "authorization-grant.schema.json"],
  ["audit-event.json", "audit-event.schema.json"],
  ["evolution-record.json", "evolution-record.schema.json"],
  ["manifest-signature-placeholder.json", "manifest-signature.schema.json"],
  ["audit-checkpoint-placeholder.json", "audit-checkpoint.schema.json"],
  ["entity-dna-package.json", "entity-package-manifest.schema.json"]
];

let failures = 0;
for (const [fixtureName, schemaName] of cases) {
  const fixture = JSON.parse(fs.readFileSync(path.join(exampleDir, fixtureName), "utf8"));
  const validate = ajv.getSchema(schemas.get(schemaName).$id);
  if (!validate(fixture)) {
    failures += 1;
    console.error("FAIL", fixtureName, validate.errors);
  } else {
    console.log("PASS", fixtureName);
  }
}

const entityValidator = ajv.getSchema(schemas.get("entity-manifest.schema.json").$id);
const entityFixture = JSON.parse(fs.readFileSync(path.join(exampleDir, "entity-volt.json"), "utf8"));
const unsafeEntity = structuredClone(entityFixture);
unsafeEntity.memory_policy.private_by_default = false;
if (entityValidator(unsafeEntity)) {
  failures += 1;
  console.error("FAIL negative case: public-by-default memory was accepted");
} else {
  console.log("PASS negative case: public-by-default memory rejected");
}

const capabilityValidator = ajv.getSchema(schemas.get("capability-descriptor.schema.json").$id);
const capabilityFixture = JSON.parse(fs.readFileSync(path.join(exampleDir, "capability-text-transform.json"), "utf8"));
const unboundedCapability = structuredClone(capabilityFixture);
delete unboundedCapability.limits.timeout_ms;
if (capabilityValidator(unboundedCapability)) {
  failures += 1;
  console.error("FAIL negative case: unbounded capability was accepted");
} else {
  console.log("PASS negative case: missing execution timeout rejected");
}

const taskValidator = ajv.getSchema(schemas.get("task-envelope.schema.json").$id);
const taskFixture = JSON.parse(fs.readFileSync(path.join(exampleDir, "task-envelope.json"), "utf8"));
const unauthorizedTask = structuredClone(taskFixture);
delete unauthorizedTask.authorization_ref;
if (taskValidator(unauthorizedTask)) {
  failures += 1;
  console.error("FAIL negative case: task without authorization reference was accepted");
} else {
  console.log("PASS negative case: missing authorization reference rejected");
}


const packageValidator = ajv.getSchema(schemas.get("entity-package-manifest.schema.json").$id);
const packageFixture = JSON.parse(fs.readFileSync(path.join(exampleDir, "entity-dna-package.json"), "utf8"));
const unsafeMemoryPackage = structuredClone(packageFixture);
unsafeMemoryPackage.memory_export = { mode: "encrypted-selected-scopes", scopes: ["profile"], recipients: [] };
if (packageValidator(unsafeMemoryPackage)) {
  failures += 1;
  console.error("FAIL negative case: encrypted memory export without recipients was accepted");
} else {
  console.log("PASS negative case: encrypted memory export requires recipients");
}
const permissionGrantPackage = structuredClone(packageFixture);
permissionGrantPackage.permission_requirements[0].granted = true;
if (packageValidator(permissionGrantPackage)) {
  failures += 1;
  console.error("FAIL negative case: package permission grant was accepted");
} else {
  console.log("PASS negative case: package cannot grant permissions");
}


const pathTraversalPackage = structuredClone(packageFixture);
pathTraversalPackage.components[0].artifact_path = "artifacts/../../outside.json";
if (packageValidator(pathTraversalPackage)) {
  failures += 1;
  console.error("FAIL negative case: package path traversal was accepted");
} else {
  console.log("PASS negative case: package artifact path traversal rejected");
}
const publicMemoryPackage = structuredClone(packageFixture);
publicMemoryPackage.memory_export = { mode: "encrypted-selected-scopes", scopes: ["profile"], recipients: ["recipient:key-1"] };
if (packageValidator(publicMemoryPackage)) {
  failures += 1;
  console.error("FAIL negative case: public-shell package with memory export was accepted");
} else {
  console.log("PASS negative case: public-shell export excludes memory");
}


const knowledgeSchemaDir = path.join(root, "schemas/v0.2");
const knowledgeExampleDir = path.join(root, "examples/v0.2");
const knowledgeAjv = new Ajv2020({ allErrors: true, strict: false, validateFormats: true });
addFormats(knowledgeAjv);
const knowledgeCases = [
  ["source-record.json", "knowledge-source.schema.json"],
  ["knowledge-node.json", "knowledge-node.schema.json"],
  ["knowledge-claim.json", "knowledge-claim.schema.json"],
  ["knowledge-edge.json", "knowledge-edge.schema.json"]
];
for (const [, schemaName] of knowledgeCases) {
  const schema = JSON.parse(fs.readFileSync(path.join(knowledgeSchemaDir, schemaName), "utf8"));
  knowledgeAjv.addSchema(schema);
}
for (const [fixtureName, schemaName] of knowledgeCases) {
  const fixture = JSON.parse(fs.readFileSync(path.join(knowledgeExampleDir, fixtureName), "utf8"));
  const validate = knowledgeAjv.getSchema(JSON.parse(fs.readFileSync(path.join(knowledgeSchemaDir, schemaName), "utf8")).$id);
  if (!validate(fixture)) {
    failures += 1;
    console.error("FAIL Knowledge Realm", fixtureName, validate.errors);
  } else {
    console.log("PASS Knowledge Realm", fixtureName);
  }
}

if (failures > 0) {
  console.error(`Contract validation failed: ${failures} case(s)`);
  process.exit(1);
}
console.log(`All ${cases.length} contract fixtures and negative checks passed.`);
