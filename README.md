# KrobeiLab Studio v5.4 — Neon Welcome Edition

Updated the welcome/start screen with a modern neon UI while keeping all previous tools.

# KrobeiLab Studio v4.9 — Hybrid AI Creative Pro

## Windows quick start / ចាប់ផ្តើមងាយៗ
1. Extract the ZIP. Install Python 3.9+ and FFmpeg (for video dubbing).
2. Double-click `START_KROBEILAB.bat`. Enter your fal.ai key from https://fal.ai/dashboard/keys and Azure Speech/Translator resource keys and matching regions from https://portal.azure.com/. Press Enter to skip a key. Default region is southeastasia; change it to your actual resource region.
3. Choose whether to save the keys for next time. Saving is OPTIONAL and stores unencrypted JSON in your own user folder (not the website or ZIP). Do not save on shared computers. Keys are not echoed by the setup prompt. `SETUP_API_KEYS.bat` changes keys; `RESET_API_SETTINGS.bat` deletes saved settings (does not revoke provider keys). Restart to apply changes.
4. The launcher enables each configured AI service only on localhost and opens your browser. Keep the terminal open. Dashboard shows whether server settings are present, NOT whether keys are valid. No real keys or paid API requests are included. The public hosting configuration still requires explicit opt-in as below.
5. Linux/macOS: run `python3 launch.py`. On Windows use the BAT files. If Python is not installed, install it from https://www.python.org/downloads/.

## Start / ចាប់ផ្តើម
Open index.html in Chrome or Edge and press START FREE. No account, login, password, or Supabase is required. Browser tools remain available without a server; external fonts and the background removal model require internet. Projects and settings stay in local browser storage (export backups before changing origin or clearing storage). Old cloud accounts are not deleted by this update.

## Hosting
Python 3.9+ and FFmpeg/ffprobe (for dubbing); the Dockerfile installs FFmpeg. Run `python server.py` and open http://127.0.0.1:8765/. On a web host set BIND_HOST=0.0.0.0 and SITE_ORIGIN to the exact HTTPS origin, and use the assigned PORT. Docker defaults to port 8080. Set variables in the host environment; .env.example is documentation and is not loaded automatically.

## Optional AI for guests
The website does not charge users, but external API providers can bill the owner. By default paid server AI is DISABLED. Set ENABLE_GUEST_VIDEO=1 and FAL_KEY for Wan video; set ENABLE_GUEST_VOICE=1 and all four Azure keys/regions for voice and video dubbing. Keys remain on the server. An anonymous signed HttpOnly cookie isolates video jobs; refresh if the server restarts. All visitors share the global hourly limits. No account, email allowlist or Supabase configuration is needed. Limits reset on process restart, do not provide billing guarantees, and are not shared across instances. Use a single worker, reverse proxy rate/body/time limits and provider budgets before exposing paid services publicly. Do not enable paid services if you do not accept the cost and abuse risk. No real API keys are included.

## 5. AI Voice Translator / បកប្រែសំឡេង AI
Create Azure Speech and Azure Translator resources in the Azure portal (https://portal.azure.com/). Choose a Speech region that supports fast transcription and the listed neural voices; copy each resource's own key and region. Translator uses the public global REST endpoint with the resource's region. Set the four AZURE_* environment variables in the host, not in HTML, and ENABLE_GUEST_VOICE=1. No account is required. Existing FAL_KEY settings remain unchanged. Configure Azure billing/quota alerts too: the in-memory hourly limit is global per server process and counts transcription, translation and synthesis separately. It resets on restart.

Open VOICE LAB → AI Voice Translator. Select source and target languages, record up to 60 seconds (HTTPS or localhost, microphone permission required), or upload an audio file up to 20 MB and 60 seconds in a format the browser can decode. Click transcribe, review/edit the text, translate, then choose a female/male synthetic voice and generate MP3. You can type text instead of recording. Text limit is 2,000 characters per request. Audio is resampled in the browser to 16 kHz mono PCM WAV before being sent to Azure fast transcription. Text goes to Translator and translated text to Speech synthesis. Audio/text are sent to Azure for processing; the app does not save them in the cloud database. This is clip-based translation, not real-time simultaneous interpretation or voice cloning. Nine language choices, including Khmer; availability depends on resource region and voice support. API requests can incur charges. No real credentials included, no deployment performed, and live provider responses have not been tested.

Reference: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/fast-transcription-create | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support | https://learn.microsoft.com/en-us/azure/ai-services/translator/text-translation/reference/v3/translate | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/rest-text-to-speech

## 6. AI Video Voice Translator / បកប្រែសំឡេងវីដេអូ

The new VOICE LAB → AI Video Voice Translator uses Azure resources, `ENABLE_GUEST_VOICE=1`, and `MAX_VOICE_REQUESTS_PER_HOUR`. No additional AI key is required. Install FFmpeg and ffprobe with libx264/AAC support on your server and put them on PATH; the included Dockerfile installs them. On non-Docker hosts install FFmpeg before starting `python server.py`. Use a host that accepts JSON request bodies up to 48 MB, allows processing requests up to 120 seconds (plus transfer time), and has adequate CPU/RAM/temp disk. The included server handles one FFmpeg operation at a time. Keep FFmpeg updated and run the server as an unprivileged user. For public production use isolation/resource limits, external rate limits, TLS, monitoring and provider budget controls.

1. Upload an MP4/MOV/WebM with an audio track (up to 60 seconds, 30 MiB, 1920×1080 or equivalent portrait pixel count; neither dimension over 1920).
2. Select source and target language and consent to server/provider processing. Extract audio and transcribe with Azure. Review or edit the transcript (maximum 2,000 characters per translation request).
3. Translate, review or edit, select male/female voice and speed, and synthesize speech. Download MP3 or translated TXT if desired.
4. Choose replacement of all original audio, or a mix with the original audio at 12% volume (includes original speech; not vocal separation). Export MP4 and preview/download the result. The output is H.264/AAC at 30 fps; dimensions are rounded down to even numbers. Audio begins at the start of the clip, is accelerated if necessary (up to 2×), and padded with silence if shorter. Long translations may need editing. No time-aligned speaker dubbing, lip sync, voice cloning or automatic subtitles.

Video is sent to the hosting server for extraction and again for export. Audio and text go to Azure for AI processing. FFmpeg work files are held in a temporary directory and removed after each operation; the app does not store the video in a cloud database. Provider data handling follows Azure terms. Preview depends on browser codec support. Azure calls can incur charges. FFmpeg extraction and both audio mix modes were tested on a synthetic short MP4; actual Azure credentials and live cloud deployment are not included.

## ID Photo
Local browser crop and adjustable vector suit overlays, custom transparent PNG, JPG/PNG DPI metadata. No AI required.


## v4.5 School uniforms
Five editable vector overlays in ID Photo: child boy, child girl, teenage boy, teenage girl, teenage shirt and tie. Default white, adjustable color, scale and placement. No cloud API is used; not photorealistic AI clothing replacement. Existing custom transparent PNG option remains available.

## v4.6 Uniform AI
Upload index.html AND server.py. Set FAL_KEY, ENABLE_GUEST_UNIFORM=1 and public HTTPS SITE_ORIGIN. Disabled by default; 3 submissions/hour per process. Provider charges apply. Images sent to fal.ai with consent. Model integration not live tested.

## v4.7 Tool Search
Bilingual local tool search, live matches, aliases and Ctrl+K shortcut. Search AI Uniform and API Status as well as main tools. No backend changes; replace index.html on GitHub and deploy latest commit.

## v4.8 Hybrid AI Creative Pro
Update BOTH index.html and server.py in the root of the GitHub repository, then deploy the latest commit in Render. Dockerfile unchanged. SITE_ORIGIN must be your actual HTTPS website origin, BIND_HOST=0.0.0.0. Retains v4.7 tools and search.

### Browser tools (no paid API key)
- Khmer OCR: Tesseract.js v5, khm/eng models, editable output. CDN/model download required; images processed locally. Review spelling.
- Auto ID Photo Sheet: A4 300/600 DPI PNG with pHYs metadata, center-crop to chosen size; 5 mm page margins, configurable gap and quantity. Import cropped file or current ID Photo preview. Print at actual size.
- QR and barcode: QR with four-module quiet zone; CODE128 printable ASCII and EAN13 with 12/13 digits. Download PNG; test scanning before use. Libraries loaded from CDN.

### Cloudflare (optional text to image)
Create a Workers AI account and an account-scoped API token with Workers AI access at https://dash.cloudflare.com/. Set CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN, ENABLE_GUEST_CLOUDFLARE=1. Uses @cf/black-forest-labs/flux-1-schnell with 4 steps. Free quota only if your account and model are eligible. No paid fallback; default 10 submissions per rolling day, shared across all visitors. The app does not enforce Cloudflare neuron or dollar caps. Check your provider plan and disable billing if you require zero charges.

### Gemini (optional Khmer prompt enhancement)
Create an API key at https://aistudio.google.com/apikey, set GEMINI_API_KEY, ENABLE_GUEST_GEMINI=1, GEMINI_MODEL to a model ID available to your project (default gemini-3.5-flash-lite). Uses generateContent. Check free tier eligibility first. Default 20 requests/day. The local prompt builder still works without a key.

### fal.ai image tools (paid credits)
Set FAL_KEY and ENABLE_GUEST_IMAGE=1 to enable: FLUX dev text-to-image; FLUX Kontext Max multi-image clothing replacement and product photo editing; FLUX Fill for manually brushed text removal, masked generative fill and padded-canvas outpainting; Qwen Image Layered for four generated image layers (PNG). Result links open provider-hosted images, not an editable PSD. No guaranteed identity, label or typography preservation. Uploads are downscaled to fit request limits (up to 1200 px longest side; expand inputs up to 850 px before padding). Text removal is brush-based, not automatic OCR detection. Cloud results may require additional resizing for print.

### Safety and costs
All new cloud services OFF by default. Existing service flags remain independent. Keys only in server environment, never in GitHub or browser. Each new cloud call requires consent, an anonymous signed guest cookie, same-origin POST, bounded request size, and a process-wide rolling-day request limit; status polling also has an hourly cap. Limits reset on restart, are not provider quotas, and cannot guarantee no charges. Use provider budget controls and avoid exposing paid endpoints publicly unless accepting abuse/cost risk. Cloudflare/Gemini free usage is conditional; this package includes no real credentials and does not provision cloud accounts. Cloud results/inputs are subject to provider privacy policies. No automatic fallback to paid providers. Provider status is configuration presence only, not live credential validation. Existing Windows launcher supports older provider configuration; new provider settings are configured through environment variables. Live credentials, external models/CDNs and production deployment are not tested by packaging.

References: https://developers.cloudflare.com/workers-ai/models/flux-1-schnell/ ; https://developers.cloudflare.com/workers-ai/platform/pricing/ ; https://ai.google.dev/gemini-api/docs/pricing ; https://fal.ai/models/fal-ai/flux-pro/v1/fill/api ; https://fal.ai/models/fal-ai/flux-pro/kontext/max/multi/api ; https://fal.ai/models/fal-ai/qwen-image-layered/api


## v4.9 — AI Slide Generator / Presentation Lab
Update BOTH `index.html` and `server.py` in GitHub, then redeploy on Render. All v4.8 tools and the existing Gemini configuration remain. Search for `slide`, `PowerPoint` or `ស្លាយ`. Choose a topic, Khmer/English, 4/6/8/10/12 slides, audience and one of four themes. Gemini mode requires consent and a configured Gemini API (`GEMINI_API_KEY`, `ENABLE_GUEST_GEMINI=1`, optional `GEMINI_MODEL` matching a model available to your project). The existing shared `MAX_GEMINI_REQUESTS_PER_DAY` limit applies to prompt and slide generation combined. Use the provider free tier if eligible; no paid fallback is configured and provider charges are possible. Limits are in-memory and reset on restart. The topic is sent to Gemini; review all generated content for accuracy.

Free Template creates an editable outline with explicit placeholders, NOT AI-generated factual content. It requires no key. Both modes support editable slide titles/bullets, preview and export to editable widescreen PPTX or plain text. PowerPoint export loads pinned PptxGenJS 4.0.0 from jsDelivr; internet access is required for the library. Khmer slides use Kantumruy Pro; install this font on the destination computer to match the layout (not embedded). Text and shapes are editable; no generated photos, citations, or animations are included.

Validation: Python and JavaScript syntax checks passed; mock Gemini JSON validation and static Chromium search, six-slide local template, editable title and PowerPoint export passed using a local copy of the pinned browser library. Live Gemini, live CDN and hosted deployment were not tested.

## v5.0 — Scan Text & Presentation Images
Upgrade from v4.9; includes all prior tools. The existing Khmer OCR tool is upgraded (search: Scan Text, OCR, Word, PDF). Accepts images and PDFs, 30 MB per file, up to 20 pages/images per run. PDF text is extracted where present; force OCR mode renders every page. Tesseract.js recognizes Khmer/English locally; PDF.js and OCR libraries/models download from public CDNs. No document content is uploaded by this tool. Review mixed-language OCR and reading order, especially tables and handwriting. Export editable UTF-8 TXT or DOCX, or use Print / Save as PDF in the browser. DOCX is text-only, not a recreation of original formatting; install Kantumruy Pro. Word export downloads JSZip from CDN.
Presentation: optional Cloudflare-generated illustrations per slide or all slides, with explicit consent; one image request per slide, subject to shared daily quota. Manual image upload works without API. Preview and PowerPoint include images. No automatic paid fallback. Existing server.py from v4.9 is unchanged; Gemini and Cloudflare credentials are optional and must remain in Render environment. Deploy both index.html and server.py if upgrading from before v4.9. Browser OCR and live providers not tested in this environment.

## v5.1 — Slide + Images
Replace index.html AND server.py on GitHub, then deploy. Quick mode defaults to six Khmer slides, realistic-style AI illustrations, one per slide. Advanced mode exposes language, count, audience, art style, cover-only or all slides. Engine and theme remain accessible. Gemini and Cloudflare consent are independent. Generate missing images skips existing images; AI image for this slide replaces the selected image. Each slide can use left/right placement, including PowerPoint export. Manual image upload and editable Free Template work without cloud credentials. Generated images are illustrations, not verified historical photographs. The status line checks configuration, not validity. Gemini slides retry HTTP 503 once, with jitter and quota counted for each attempt. No automatic model or paid-provider switch. On Render, retain GEMINI_API_KEY, ENABLE_GUEST_GEMINI=1 and a supported GEMINI_MODEL. For AI images set CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN, ENABLE_GUEST_CLOUDFLARE=1, MAX_CF_REQUESTS_PER_DAY=10 (one request per image, shared process limit). Keep provider accounts on Free plans if eligible; application limits reset on restart and do not guarantee zero bills. No API credentials included. Real API calls and deployment require owner configuration.


## v5.2 Multi AI Engine
Replace index.html and server.py together. Auto uses configured Gemini primary then GEMINI_BACKUP_MODEL, then Cloudflare text if configured and separately consented. Gemini mode tries only Gemini models; Cloudflare mode requires Cloudflare text consent. The optional Free Template fallback creates placeholders, never claims to be generated AI text. Tests make actual small API calls and consume quota; the image test creates a small test visual, not a slide. Existing Auto Images and manual image upload remain. If image generation fails, generated slides and completed images remain exportable. Cloudflare text and images share MAX_CF_REQUESTS_PER_DAY. Model and total Gemini rolling request limits are in memory, reset on restart, and do not guarantee provider billing limits. Keep free plan and cloud flags off until ready. No fal.ai paid fallback. Set GEMINI_BACKUP_MODEL=gemini-3.8-flash; GEMINI_MODEL=gemini-3.5-flash-lite (or models available in your project). Cloudflare uses @cf/meta/llama-3.3-70b-instruct-fp8-fast; Khmer quality may vary. Keep API keys server-side. Never reuse an exposed key. Mock tests only; actual provider credentials and deployment not tested.


## v5.4 Khmer Element & Vector Library
- New ASSET LAB with 83 built-in original Khmer-inspired SVG designs (decorative interpretations, not verified historical replicas). Search Khmer/English; filter by category; save favorites; recolor built-in vectors; export SVG and transparent PNG (1024/2048/4096 px long edge); ZIP export of visible results.
- My Library imports SVG (safe basic shapes only), PNG, JPG and WEBP. IndexedDB stores personal assets on this browser/origin; favorites use localStorage. No server or account sync. Limit 200 assets, approximately 80 MB total, 10 MB per file (SVG 1 MB). Browser quota may be smaller. Backup ZIP contains asset files; re-import them after extracting, favorites are not included. Imported artwork retains its original color.
- No API key needed. Built-in elements are embedded in index.html; only replace index.html on GitHub if currently running v5.2. Server is unchanged.
- Testing: JavaScript syntax and SVG/ZIP validation passed; browser navigation blocked by environment policy. Browser functionality and hosting not verified.
