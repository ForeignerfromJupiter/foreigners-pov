import { SETUP_FIELDS, setupComplete, total, canSend, nextNumber } from "./invoice.js";
const S = (k, d) => JSON.parse(localStorage.getItem(k) || "null") ?? d;
let profile = S("tally.profile", {});
let sent = S("tally.sent", []);
let draft = S("tally.draft", { client: "", lines: [{ desc: "", qty: 1, price: "" }] });
const save = () => { localStorage.setItem("tally.profile", JSON.stringify(profile)); localStorage.setItem("tally.sent", JSON.stringify(sent)); localStorage.setItem("tally.draft", JSON.stringify(draft)); };
const LABELS = { businessName: "Business name", address: "Business address", taxId: "Tax ID", logo: "Logo (image URL)", bankDetails: "Bank details for payment" };
const app = document.getElementById("app");

function setup() {
  app.innerHTML = `<div class="panel"><p class="steps">Step 1 of 2</p><h1>Set up your business</h1>
  <p class="muted">We need these before you can create invoices.</p>
  <form id="f">${SETUP_FIELDS.map((f) => `<div class="field"><label for="${f}">${LABELS[f]} *</label><input id="${f}" value="${profile[f] || ""}"></div>`).join("")}
  <p class="err" id="e"></p><button class="primary">Continue</button></form></div>`;
  document.getElementById("f").onsubmit = (ev) => {
    ev.preventDefault();
    SETUP_FIELDS.forEach((f) => (profile[f] = document.getElementById(f).value));
    if (!setupComplete(profile)) { document.getElementById("e").textContent = "All fields are required."; return; }
    save(); render();
  };
}
function editor() {
  app.innerHTML = `<div class="panel"><p class="steps">Step 2 of 2</p><h1>New invoice ${nextNumber(sent)}</h1>
  <div class="field"><label for="client">Bill to</label><input id="client" value="${draft.client}"></div>
  <table id="lines"></table><button id="addl">+ Add line</button>
  <p><strong>Total: £<span id="tot"></span></strong></p><p class="err" id="e"></p>
  <button class="primary" id="send">Send invoice</button></div>`;
  const lines = document.getElementById("lines");
  const draw = () => {
    lines.innerHTML = draft.lines.map((l, i) => `<tr><td><input aria-label="Description" data-i="${i}" data-k="desc" value="${l.desc}"></td><td><input aria-label="Quantity" data-i="${i}" data-k="qty" value="${l.qty}" size="3"></td><td><input aria-label="Price" data-i="${i}" data-k="price" value="${l.price}" size="6"></td></tr>`).join("");
    document.getElementById("tot").textContent = total(draft.lines).toFixed(2);
  };
  lines.oninput = (e) => { const { i, k } = e.target.dataset; draft.lines[i][k] = e.target.value; document.getElementById("tot").textContent = total(draft.lines).toFixed(2); save(); };
  document.getElementById("client").oninput = (e) => { draft.client = e.target.value; save(); };
  document.getElementById("addl").onclick = () => { draft.lines.push({ desc: "", qty: 1, price: "" }); draw(); };
  document.getElementById("send").onclick = () => {
    const errs = canSend(profile, draft);
    if (errs.length) { document.getElementById("e").textContent = errs.join(" "); return; }
    sent.push({ ...draft, number: nextNumber(sent), total: total(draft.lines), at: Date.now() });
    draft = { client: "", lines: [{ desc: "", qty: 1, price: "" }] }; save();
    app.innerHTML = `<div class="panel"><h1>Sent ${sent.at(-1).number}</h1><p>£${sent.at(-1).total.toFixed(2)} to ${sent.at(-1).client}.</p></div>`;
  };
  draw();
}
function render() {
  document.getElementById("who").textContent = profile.businessName || "New account";
  setupComplete(profile) ? editor() : setup();
}
render();
