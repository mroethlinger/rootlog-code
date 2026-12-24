// n8n Code node: compare Intune devices with the CMDB by serial number.
// Expects nodes named 'Intune' (Graph response) and 'CMDB' (list with serial, name, model, osVersion, user, id).
const clean = s => (s || '').trim().toUpperCase();
const junk = ['', '0', 'DEFAULTSTRING', 'TOBEFILLEDBYO.E.M.', 'SYSTEMSERIALNUMBER'];
const usable = s => !junk.includes(s.replace(/\s/g, ''));

const intune = $('Intune').all().flatMap(i => i.json.value || []);
const cmdb = $('CMDB').all().map(i => i.json);

// An empty answer means something is wrong. Better stop.
if (!intune.length) throw new Error('Intune returned no devices');

const known = new Map(cmdb.map(c => [clean(c.serial), c]));
const seen = new Set();
const out = [];

for (const d of intune) {
  const serial = clean(d.serialNumber);
  if (!usable(serial) || seen.has(serial)) {
    out.push({ action: 'review', serial, name: d.deviceName });
    continue;
  }
  seen.add(serial);
  const data = { serial, name: d.deviceName, model: d.model,
                 osVersion: d.osVersion, user: d.userPrincipalName };
  const ci = known.get(serial);
  if (!ci) out.push({ action: 'create', ...data });
  else if (['name', 'model', 'osVersion', 'user'].some(k => (ci[k] || '') !== (data[k] || '')))
    out.push({ action: 'update', id: ci.id, ...data });
}

// In the CMDB but not in Intune: report, do not delete.
for (const [serial, ci] of known)
  if (!seen.has(serial)) out.push({ action: 'review', id: ci.id, serial, name: ci.name });

return out.map(json => ({ json }));
