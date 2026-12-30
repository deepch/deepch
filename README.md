# Andrey Semochkin

**Software architect for security, video surveillance, and video streaming.**
Over twenty years I have designed more than a thousand systems and applications, covering the whole path from the camera to the screen where someone watches it.

![Go](https://img.shields.io/badge/Go-primary-00ADD8?logo=go&logoColor=white)
![WebRTC](https://img.shields.io/badge/WebRTC-WHIP%20%2F%20WHEP-333?logo=webrtc)
![RTSP](https://img.shields.io/badge/RTSP-ONVIF-555)
![AI-first](https://img.shields.io/badge/AI--first-on%20the%20live%20path-8A2BE2)

---

### How I work

**AI-first, for real.** The model runs on the live path, not just in a slide deck. I choose the model, decide what it is allowed to see, and plan what the system does when the model is wrong. Frames stay inside the perimeter. I treat the model as part of the architecture, not a feature added on top.

**Software Factory.** I aim for a factory where the path from a decision to a working stream is short, repeatable, and safe to change.

**Hyper Agility** is how fast that factory runs. A new model, protocol, or camera can join the system without rebuilding the whole plant.

> Camera → protocol → model → policy → screen.
> Every arrow is a decision. I own all of them.

---

### The path I design

```mermaid
flowchart LR
  CAM[Camera<br/>RTSP · ONVIF · DVRIP] --> EDGE[Edge agent<br/>Go, one binary]
  EDGE --> AI[Model on the live path<br/>sees only what it's allowed]
  EDGE --> RELAY[Relay / archive]
  AI --> POLICY[Policy<br/>what happens when it's wrong]
  RELAY --> VIEW[Browser · Player · TV<br/>WebRTC · HLS · fMP4 · MJPEG]
  POLICY --> VIEW
```

---

### About these repositories

The projects below are learning resources. Most streaming servers forward compressed tracks in one Go binary. RTSPtoImage uses FFmpeg for decoding. See each project for its build requirements, supported codecs and network setup.

#### WebRTC ingest and playback over WHIP and WHEP

| | What it does |
|---|---|
| [WHIPtoRTSP](https://github.com/deepch/WHIPtoRTSP) | Publish from OBS over WHIP, watch as RTSP |
| [RTSPtoWHEP](https://github.com/deepch/RTSPtoWHEP) | RTSP cameras served over WHEP |
| [WHIPtoHLS](https://github.com/deepch/WHIPtoHLS) | WHIP in from OBS or a browser, HLS out |

#### Streaming servers and tools

| Project | What it does |
|---|---|
| [RTSPtoWebRTC](https://github.com/deepch/RTSPtoWebRTC) | RTSP into the browser over WebRTC |
| [RTSPtoWeb](https://github.com/deepch/RTSPtoWeb) | RTSP on a web page as MSE, WebRTC, or HLS |
| [RTSPtoWSMP4f](https://github.com/deepch/RTSPtoWSMP4f) | fMP4 over WebSocket, played with MSE |
| [RTSPtoHLS](https://github.com/deepch/RTSPtoHLS) | HLS from an RTSP camera |
| [RTSPtoImage](https://github.com/deepch/RTSPtoImage) | A JPEG still or an MJPEG stream |
| [RTSPtoHLSLL](https://github.com/deepch/RTSPtoHLSLL) | Low-latency HLS on fMP4 segments |
| [RTSPtoRTMP](https://github.com/deepch/RTSPtoRTMP) | A camera, out to YouTube or Twitch |
| [DVRIPtoWebRTC](https://github.com/deepch/DVRIPtoWebRTC) | DVRIP recorders in the browser over WebRTC |
| [RTMPtoWebRTC](https://github.com/deepch/RTMPtoWebRTC) | RTMP into the browser over WebRTC |
| [SRTtoWebRTC](https://github.com/deepch/SRTtoWebRTC) | SRT ingest in listener or caller mode, WebRTC playback in a browser |

#### Go libraries, file tools and examples

| Project | What it does |
|---|---|
| [vdk](https://github.com/deepch/vdk) | The libraries behind the streams: RTSP, RTMP, SRT, MP4, MPEG-TS, WebRTC |
| [onvif](https://github.com/deepch/onvif) | ONVIF client and local UI for discovery, profiles, events and playback |
| [mp4-recovery-tools](https://github.com/deepch/mp4-recovery-tools) | Repairs a broken MP4 and reports what was dropped |
| [mkv_test](https://github.com/deepch/mkv_test) | Fixed-path example of remuxing Matroska into MP4 with vdk |

---

### Toolbox

**Go** is the language I reach for first. **JavaScript, Python, C, and bash** come in when the job needs them.
Protocols: RTSP · RTMP · SRT · WebRTC (WHIP/WHEP) · HLS / LL-HLS · fMP4 · MPEG-TS · MJPEG · ONVIF · DVRIP.

### Writing

I write new documentation in **English**. For translations, use the language links at the top of each project’s README.

---

📍 Valencia, Spain · Architecture and streaming work: [andreydeepweb@gmail.com](mailto:andreydeepweb@gmail.com) · [LinkedIn](https://www.linkedin.com/in/deepch/)
