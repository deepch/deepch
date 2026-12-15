# Andrey Semochkin

**Software architect for security, video surveillance, and video streaming.**
Over twenty years I have designed more than a thousand systems and applications, covering the whole path from the camera to the screen where someone watches it.

![Go](https://img.shields.io/badge/Go-primary-00ADD8?logo=go&logoColor=white)
![WebRTC](https://img.shields.io/badge/WebRTC-WHIP%20%2F%20WHEP-333?logo=webrtc)
![RTSP](https://img.shields.io/badge/RTSP-ONVIF-555)
![AI-first](https://img.shields.io/badge/AI--first-on%20the%20live%20path-8A2BE2)
![Stars](https://img.shields.io/badge/stars-~4.5k-yellow?logo=github)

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

**These repositories are for learning, not production.** They show the same ideas at a small scale:

- **One Go binary**, no ffmpeg or GStreamer
- **No transcoding** where none is needed
- **WebRTC through WHIP and WHEP**
- **The stream goes straight into the browser**

#### New: WebRTC ingest and playback over WHIP / WHEP

| | What it does |
|---|---|
| [WHIPtoRTSP](https://github.com/deepch/WHIPtoRTSP) | Publish from OBS over WHIP, watch as RTSP |
| [RTSPtoWHEP](https://github.com/deepch/RTSPtoWHEP) | RTSP cameras served over WHEP |
| [WHIPtoHLS](https://github.com/deepch/WHIPtoHLS) | WHIP in from OBS or a browser, HLS out |

#### The projects people star

| | What it does | Stars |
|---|---|---:|
| [RTSPtoWebRTC](https://github.com/deepch/RTSPtoWebRTC) | RTSP into the browser over WebRTC | 1,792 |
| [RTSPtoWeb](https://github.com/deepch/RTSPtoWeb) | RTSP on a web page as MSE, WebRTC, or HLS | 1,704 |
| [vdk](https://github.com/deepch/vdk) | The libraries behind the streams: RTSP, RTMP, SRT, MP4, MPEG-TS, WebRTC | 484 |
| [RTSPtoWSMP4f](https://github.com/deepch/RTSPtoWSMP4f) | fMP4 over WebSocket, played with MSE | 283 |
| [RTSPtoHLS](https://github.com/deepch/RTSPtoHLS) | HLS from an RTSP camera | 102 |
| [RTSPtoImage](https://github.com/deepch/RTSPtoImage) | A JPEG still or an MJPEG stream | 49 |
| [RTSPtoHLSLL](https://github.com/deepch/RTSPtoHLSLL) | Low-latency HLS on fMP4 segments | 40 |
| [RTSPtoRTMP](https://github.com/deepch/RTSPtoRTMP) | A camera, out to YouTube or Twitch | 38 |
| [DVRIPtoWebRTC](https://github.com/deepch/DVRIPtoWebRTC) | DVRIP recorders in the browser over WebRTC | 9 |
| [RTMPtoWebRTC](https://github.com/deepch/RTMPtoWebRTC) | RTMP into the browser over WebRTC | 9 |
| [onvif](https://github.com/deepch/onvif) | A complete ONVIF client for Go: all services, events, Media and Media2 | 3 |
| [mp4-recovery-tools](https://github.com/deepch/mp4-recovery-tools) | Repairs a broken MP4 and reports what was dropped | 1 |

---

### Toolbox

**Go** is the language I reach for first. **JavaScript, Python, C, and bash** come in when the job needs them.
Protocols: RTSP · RTMP · SRT · WebRTC (WHIP/WHEP) · HLS / LL-HLS · fMP4 · MPEG-TS · MJPEG · ONVIF · DVRIP.

### Writing

I write in **English**, both code and text: READMEs, design notes, and how-tos for every repository here.

---

📍 Valencia, Spain · Architecture and streaming work: [andreydeepweb@gmail.com](mailto:andreydeepweb@gmail.com) · [LinkedIn](https://www.linkedin.com/in/deepch/)
