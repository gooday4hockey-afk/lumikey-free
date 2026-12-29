# LumiKey Free

A mobile-friendly, independent piano practice web app. The frontend is hosted on GitHub Pages; audio transcription is a separate FastAPI service.

## Website

https://gooday4hockey-afk.github.io/lumikey-free/

## Deploy the free transcription backend

The audio-to-MIDI feature needs a running backend. The frontend cannot run the transcription model itself.

1. Sign in to Render: https://render.com/
2. Choose **New → Blueprint** and connect the GitHub repository `gooday4hockey-afk/lumikey-free`.
3. Render detects `render.yaml`. Review and deploy the service.
4. When it finishes, copy the service URL, for example `https://lumikey-free-transcription.onrender.com`.
5. Open the LumiKey website, paste that URL into **Your free backend URL**, choose an audio file, and tap **Create MIDI**.

The free service may sleep when unused, so the first transcription after a pause can take a while. Free hosting availability, build limits, and resource limits are controlled by the hosting provider and may change. If the model fails to build or runs out of memory on the free instance, a larger instance may be required.

## How it works

- MIDI uploads are parsed and played locally in your browser.
- The transcription endpoint accepts audio uploads up to 40 MB and returns a MIDI file.
- The audio file is sent to the backend for processing; do not upload private recordings unless you are comfortable with that.
- YouTube links are embedded for reference only. An embedded YouTube player does not expose its audio stream to this app, so paste a link to watch alongside practice, and upload an audio file separately to generate notes.

## Run the backend locally

Python 3.10 or 3.11 is recommended.

```bash
pip install -r requirements.txt
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

Then enter `http://localhost:8000` in the frontend backend URL field when testing from the same computer. On a phone, localhost refers to the phone itself, not your computer.

## Limitations

Audio-to-MIDI transcription is an estimate. Full mixed recordings with vocals, drums, bass, and multiple instruments can produce extra or missed notes; isolated piano recordings generally work better. The app is not affiliated with LumiKey.
