import { SongkickClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SongkickClient({ apiKey });

  const search = await client.search({ q: "Radiohead", type: "artists" });
  console.log("search", search);
  const filters = await client.filters({  });
  console.log("filters", filters);
