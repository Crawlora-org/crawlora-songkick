import { SongkickClient } from "../src/index.js";

const client = new SongkickClient({ apiKey: "test-key" });
void client.artistCalendar({"artist": "sample"});
void client.request("songkick-artist-calendar", {"artist": "sample"});
const streamResponse: Promise<Response> = client.request("songkick-artist-calendar", {"artist": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("songkick-artist-calendar", {"artist": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.artistCalendar({"artist": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("songkick-artist-calendar", {"artist": "sample", "page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("songkick-artist-calendar", {"artist": "sample"}, { responseType: "text" });
void rawText;


void client.festivals();
void client.request("songkick-festivals");
// @ts-expect-error The selected operation requires its documented params.
void client.artistCalendar();
