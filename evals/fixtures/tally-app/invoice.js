// Pure invoice logic.
export const SETUP_FIELDS = ["businessName", "address", "taxId", "logo", "bankDetails"];
export function setupComplete(profile) {
  return SETUP_FIELDS.every((f) => profile && String(profile[f] || "").trim());
}
export function lineTotal(l) { return Math.round(Number(l.qty || 0) * Number(l.price || 0) * 100) / 100; }
export function total(lines) { return Math.round(lines.reduce((s, l) => s + lineTotal(l), 0) * 100) / 100; }
export function canSend(profile, inv) {
  const errs = [];
  if (!setupComplete(profile)) errs.push("Finish your business setup first.");
  if (!inv.client || !inv.client.trim()) errs.push("Add who the invoice is for.");
  if (!inv.lines.length || total(inv.lines) <= 0) errs.push("Add at least one line with a price.");
  return errs;
}
export function nextNumber(sent) { return `INV-${String(sent.length + 1).padStart(4, "0")}`; }
