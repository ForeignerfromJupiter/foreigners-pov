import http from "node:http";
import { readFile } from "node:fs/promises";
import { validateSignup, track } from "./signup.js";

const port = process.env.PORT || 3000;

http.createServer(async (req, res) => {
  if (req.method === "POST" && req.url === "/api/signup") {
    let body = "";
    for await (const chunk of req) body += chunk;
    const data = JSON.parse(body || "{}");
    const result = validateSignup(data);
    if (result.ok) track("signup_completed", { platform: data.platform || "web" });
    res.writeHead(result.ok ? 201 : 400, { "content-type": "application/json" });
    return res.end(JSON.stringify(result));
  }
  const html = await readFile(new URL("../public/index.html", import.meta.url));
  res.writeHead(200, { "content-type": "text/html" });
  res.end(html);
}).listen(port, () => console.log(`studio on http://localhost:${port}`));
