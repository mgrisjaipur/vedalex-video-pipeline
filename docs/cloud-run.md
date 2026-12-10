# Running fully online (no laptop)

Goal (Preety, 2026-12-10): the whole run happens in the cloud. Nothing is downloaded to her desktop; files go to Drive.
Her laptop can be off.

## How it runs
| Step | Online tool | Notes |
|---|---|---|
| Generate clips, images, VO | **Higgsfield MCP connector** `https://mcp.higgsfield.ai/mcp` | Signs in to the same Higgsfield account and spends the same plan credits (~1400). Replaces the Chrome page scripts in `browser-js/`. |
| Get the files | `curl` from the cloud session | The clip URLs are on `d8j0ntlcm91z4.cloudfront.net`; that host must be allowed in the cloud environment. |
| Edit | `edit/make_short.py` in the cloud session (ffmpeg + Pillow are already there) | Same script. |
| Save | Google Drive connector | `Vedalex Shorts/<date>/`; keep files under ~7.5 MB (`"crf": 22`). Raw clips can go to a `raw/` subfolder. |
| Product PNGs | `assets/products/` in this repo (copied once from Drive) | Avoids the 10 MB connector download limit every day. |
| Daily schedule | Claude scheduled task in this project | Runs the batch each day at a set time. |
| Posting | Needs platform API access (see below) or stays a manual step after Preety approves. | |

## What Preety needs to provide
1. **Connect Higgsfield to Claude:** claude.ai > Settings > Connectors > Add custom connector, URL `https://mcp.higgsfield.ai/mcp`, then sign in to Higgsfield. (Needs an active paid plan; MCP generations use plan credits.) New threads pick it up.
2. **Allow the Higgsfield file host** `d8j0ntlcm91z4.cloudfront.net` in the project's cloud environment (Project settings > Cloud environment > Network access > Allowed domains), or approve Claude's request to add it.
3. **Create the empty GitHub repo** `vedalex-video-pipeline` (private) so the code can be pushed.
4. **Website URL** for end cards and captions.
5. **Posting automatically (optional):**
   - YouTube: a Google Cloud project with YouTube Data API v3 enabled, an OAuth client, and a refresh token for the channel.
   - Instagram + Facebook: Instagram must be a Business/Creator account linked to the Facebook Page; a Meta app with `instagram_content_publish` and `pages_manage_posts`, and a long-lived Page access token.
   Tokens are saved as cloud environment secrets, never in this repo. Until then, posting is done by Preety (or with her browser) after she approves the batch.

## Open questions to check on first run
- Whether the Higgsfield MCP offers Kling 3.0 with start/end frames, and Nano Banana Pro. If Kling 3.0 is missing, use the nearest Kling model and re-measure costs in `scripts/plan_credits.py`.
- Whether the MCP can take an image by URL or upload (needed for the s3 start frame). If not, generate s3 text-to-video with the same person description as s1; the product shot uses the free no-AI animation, so no upload is needed for it.
