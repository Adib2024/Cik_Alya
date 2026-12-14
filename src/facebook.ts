// Post to the Cik Alya Facebook Page through the Meta Graph API.
//
// The Page access token is never read from this repo or an env var: in the
// cloud environment the network proxy injects it into every request to
// graph.facebook.com. Locally, set FB_PAGE_TOKEN to send it yourself.
//
// Usage:
//   npm run -s fb -- text  --message-file msg.txt [--at 2026-12-15T07:00:00+08:00]
//   npm run -s fb -- video --url https://... --description-file d.txt [--title "..."] [--at ...]
//   npm run -s fb -- status <post-or-video-id>
//   npm run -s fb -- delete <post-id>
//   npm run -s fb -- scheduled
//
// --at schedules the post (Meta requires 10 minutes to 30 days ahead);
// without it the post is published immediately. Output is JSON.

import { readFileSync } from "node:fs";

const PAGE_ID = process.env.FB_PAGE_ID ?? "1633037906554248";
const API = "https://graph.facebook.com/v21.0";

function headers(): Record<string, string> {
  const token = process.env.FB_PAGE_TOKEN;
  return token ? { Authorization: `Bearer ${token}` } : {};
}

async function call(method: string, path: string, params: Record<string, string> = {}) {
  const url = new URL(API + path);
  let body: URLSearchParams | undefined;
  if (method === "GET" || method === "DELETE") {
    for (const [k, v] of Object.entries(params)) url.searchParams.set(k, v);
  } else {
    body = new URLSearchParams(params);
  }
  const res = await fetch(url, { method, headers: headers(), body });
  const json = (await res.json()) as any;
  if (!res.ok || json.error) {
    throw new Error(`${method} ${path} -> ${res.status} ${JSON.stringify(json.error ?? json)}`);
  }
  return json;
}

function arg(name: string): string | undefined {
  const i = process.argv.indexOf(`--${name}`);
  return i > -1 ? process.argv[i + 1] : undefined;
}

function textArg(name: string): string {
  const file = arg(`${name}-file`);
  const value = file ? readFileSync(file, "utf8") : arg(name);
  if (!value?.trim()) throw new Error(`--${name} or --${name}-file is required`);
  return value.trim();
}

function schedule(): Record<string, string> {
  const at = arg("at");
  if (!at) return {};
  const ts = Math.floor(new Date(at).getTime() / 1000);
  if (!Number.isFinite(ts)) throw new Error(`bad --at: ${at}`);
  const ahead = ts - Date.now() / 1000;
  if (ahead < 600 || ahead > 30 * 86400) {
    throw new Error("--at must be 10 minutes to 30 days ahead (Meta rule)");
  }
  return { published: "false", scheduled_publish_time: String(ts) };
}

async function main() {
  const [cmd, id] = process.argv.slice(2);
  let out: unknown;
  switch (cmd) {
    case "text":
      out = await call("POST", `/${PAGE_ID}/feed`, { message: textArg("message"), ...schedule() });
      break;
    case "video": {
      const url = arg("url");
      if (!url) throw new Error("--url is required (public video URL)");
      const params: Record<string, string> = {
        file_url: url,
        description: textArg("description"),
        ...schedule(),
      };
      const title = arg("title");
      if (title) params.title = title;
      out = await call("POST", `/${PAGE_ID}/videos`, params);
      break;
    }
    case "status":
      out = await call("GET", `/${id}`, {
        fields: id?.includes("_")
          ? "id,message,created_time,is_published,scheduled_publish_time,permalink_url"
          : "id,description,created_time,published,scheduled_publish_time,permalink_url,status",
      });
      break;
    case "delete":
      out = await call("DELETE", `/${id}`);
      break;
    case "scheduled":
      out = await call("GET", `/${PAGE_ID}/scheduled_posts`, {
        fields: "id,message,scheduled_publish_time",
      });
      break;
    default:
      throw new Error("command must be text | video | status | delete | scheduled");
  }
  console.log(JSON.stringify(out, null, 2));
}

main().catch((e) => {
  console.error(e.message);
  process.exit(1);
});
