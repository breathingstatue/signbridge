import {
  DrawingUtils,
  FilesetResolver,
  GestureRecognizer
} from "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.12";

const fallbackPack = {
  id: "starter-global",
  name: "Starter global church gestures",
  signLanguage: "Prototype gesture set",
  region: "Global",
  outputLanguage: "English",
  communityReview: "not-reviewed",
  notes: "Fallback pack loaded when external language pack files are unavailable.",
  phrases: {
    Open_Palm: "Amen.",
    Closed_Fist: "[pause]",
    Pointing_Up: "God.",
    Thumb_Up: "Yes.",
    Thumb_Down: "No.",
    Victory: "Praise.",
    ILoveYou: "I love you."
  }
};

const state = {
  activePack: fallbackPack,
  activePackId: fallbackPack.id,
  cameraStream: null,
  sourceMode: "device",
  recognizer: null,
  drawingUtils: null,
  running: false,
  mirrored: true,
  lastGesture: "None",
  stableCount: 0,
  lastAppendAt: 0,
  languagePacks: [fallbackPack],
  signMap: { ...fallbackPack.phrases }
};

const elements = {
  appStatus: document.querySelector("#appStatus"),
  cameraFeed: document.querySelector("#cameraFeed"),
  overlay: document.querySelector("#overlay"),
  emptyState: document.querySelector("#emptyState"),
  startButton: document.querySelector("#startButton"),
  stopButton: document.querySelector("#stopButton"),
  flipButton: document.querySelector("#flipButton"),
  sourceModeSelect: document.querySelector("#sourceModeSelect"),
  cameraDeviceSelect: document.querySelector("#cameraDeviceSelect"),
  refreshCamerasButton: document.querySelector("#refreshCamerasButton"),
  deviceSourceControls: document.querySelector("#deviceSourceControls"),
  urlSourceControls: document.querySelector("#urlSourceControls"),
  streamUrlInput: document.querySelector("#streamUrlInput"),
  sourceHelp: document.querySelector("#sourceHelp"),
  gestureName: document.querySelector("#gestureName"),
  gestureConfidence: document.querySelector("#gestureConfidence"),
  captionCandidate: document.querySelector("#captionCandidate"),
  brailleOutput: document.querySelector("#brailleOutput"),
  liveRegion: document.querySelector("#liveRegion"),
  focusButton: document.querySelector("#focusButton"),
  copyButton: document.querySelector("#copyButton"),
  downloadButton: document.querySelector("#downloadButton"),
  clearButton: document.querySelector("#clearButton"),
  manualForm: document.querySelector("#manualForm"),
  manualPhrase: document.querySelector("#manualPhrase"),
  confidenceInput: document.querySelector("#confidenceInput"),
  confidenceValue: document.querySelector("#confidenceValue"),
  stableFramesInput: document.querySelector("#stableFramesInput"),
  cooldownInput: document.querySelector("#cooldownInput"),
  languagePackSelect: document.querySelector("#languagePackSelect"),
  languagePackSummary: document.querySelector("#languagePackSummary"),
  signMapInput: document.querySelector("#signMapInput"),
  saveMapButton: document.querySelector("#saveMapButton"),
  resetMapButton: document.querySelector("#resetMapButton")
};

function setStatus(message, type = "info") {
  elements.appStatus.textContent = message;
  elements.appStatus.style.color = type === "error" ? "var(--danger)" : "var(--accent)";
}

function formatPercent(value) {
  return `${Math.round(value * 100)}%`;
}

function setSourceControlsDisabled(disabled) {
  elements.sourceModeSelect.disabled = disabled;
  elements.cameraDeviceSelect.disabled = disabled;
  elements.refreshCamerasButton.disabled = disabled;
  elements.streamUrlInput.disabled = disabled;
}

function updateSourceMode() {
  state.sourceMode = elements.sourceModeSelect.value;
  const isDeviceMode = state.sourceMode === "device";
  elements.deviceSourceControls.classList.toggle("hidden", !isDeviceMode);
  elements.urlSourceControls.classList.toggle("hidden", isDeviceMode);
  elements.sourceHelp.textContent = isDeviceMode
    ? "Use this for USB webcams, DroidCam, Iriun, Camo, OBS Virtual Camera, or any phone-webcam app that appears as a camera device."
    : "Experimental: works only for browser-compatible video URLs that allow frame access. VDO.Ninja and RTSP streams usually need OBS Virtual Camera first.";
}

async function refreshCameraDevices() {
  if (!navigator.mediaDevices?.enumerateDevices) {
    setStatus("This browser cannot list cameras", "error");
    return;
  }

  try {
    const devices = await navigator.mediaDevices.enumerateDevices();
    const videoInputs = devices.filter((device) => device.kind === "videoinput");
    const currentValue = elements.cameraDeviceSelect.value;
    elements.cameraDeviceSelect.innerHTML = "";

    const defaultOption = document.createElement("option");
    defaultOption.value = "";
    defaultOption.textContent = "Default camera";
    elements.cameraDeviceSelect.append(defaultOption);

    videoInputs.forEach((device, index) => {
      const option = document.createElement("option");
      option.value = device.deviceId;
      option.textContent = device.label || `Camera ${index + 1}`;
      elements.cameraDeviceSelect.append(option);
    });

    if ([...elements.cameraDeviceSelect.options].some((option) => option.value === currentValue)) {
      elements.cameraDeviceSelect.value = currentValue;
    }

    setStatus(videoInputs.length ? `${videoInputs.length} camera source(s) found` : "No camera sources found");
  } catch (error) {
    setStatus(`Camera list error: ${error.message}`, "error");
  }
}

function customMapKey(packId) {
  return `signbridge.signMap.${packId}`;
}

async function loadLanguagePacks() {
  try {
    const indexResponse = await fetch("./language-packs/index.json");
    if (!indexResponse.ok) {
      throw new Error(`Pack index returned ${indexResponse.status}`);
    }

    const packIndex = await indexResponse.json();
    const packs = await Promise.all(
      packIndex.packs.map(async (pack) => {
        const response = await fetch(`./language-packs/${pack.file}`);
        if (!response.ok) {
          throw new Error(`${pack.file} returned ${response.status}`);
        }
        return response.json();
      })
    );

    state.languagePacks = packs;
  } catch (error) {
    state.languagePacks = [fallbackPack];
    setStatus(`Using fallback pack: ${error.message}`, "error");
  }
}

function renderPackOptions() {
  elements.languagePackSelect.innerHTML = "";

  for (const pack of state.languagePacks) {
    const option = document.createElement("option");
    option.value = pack.id;
    option.textContent = `${pack.name} (${pack.region})`;
    elements.languagePackSelect.append(option);
  }
}

function applyLanguagePack(packId, useSavedCustomMap = true) {
  const pack = state.languagePacks.find((candidate) => candidate.id === packId) ?? state.languagePacks[0];
  state.activePack = pack;
  state.activePackId = pack.id;
  elements.languagePackSelect.value = pack.id;
  localStorage.setItem("signbridge.activePackId", pack.id);

  let nextMap = { ...pack.phrases };
  const saved = localStorage.getItem(customMapKey(pack.id));
  if (useSavedCustomMap && saved) {
    try {
      nextMap = JSON.parse(saved);
    } catch {
      nextMap = { ...pack.phrases };
    }
  }

  state.signMap = nextMap;
  elements.signMapInput.value = JSON.stringify(state.signMap, null, 2);
  elements.languagePackSummary.textContent =
    `${pack.signLanguage} -> ${pack.outputLanguage}. Community review: ${pack.communityReview}. ${pack.notes}`;
}

function loadInitialPack() {
  renderPackOptions();
  const savedPackId = localStorage.getItem("signbridge.activePackId");
  const initialPackId = state.languagePacks.some((pack) => pack.id === savedPackId)
    ? savedPackId
    : state.languagePacks[0].id;
  applyLanguagePack(initialPackId);
}

function saveSignMap() {
  try {
    const nextMap = JSON.parse(elements.signMapInput.value);
    state.signMap = nextMap;
    localStorage.setItem(customMapKey(state.activePackId), JSON.stringify(nextMap));
    setStatus("Phrase map saved");
  } catch {
    setStatus("Phrase map must be valid JSON", "error");
  }
}

function appendPhrase(phrase) {
  const trimmed = phrase.trim();
  if (!trimmed) {
    return;
  }

  const current = elements.brailleOutput.value.trim();
  elements.brailleOutput.value = current ? `${current} ${trimmed}` : trimmed;
  elements.liveRegion.textContent = trimmed;
  elements.brailleOutput.scrollTop = elements.brailleOutput.scrollHeight;
}

async function initRecognizer() {
  if (state.recognizer) {
    return;
  }

  setStatus("Loading recognition model");
  const vision = await FilesetResolver.forVisionTasks(
    "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.12/wasm"
  );

  state.recognizer = await GestureRecognizer.createFromOptions(vision, {
    baseOptions: {
      modelAssetPath:
        "https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/1/gesture_recognizer.task",
      delegate: "GPU"
    },
    runningMode: "VIDEO",
    numHands: 2
  });

  state.drawingUtils = new DrawingUtils(elements.overlay.getContext("2d"));
}

async function startCamera() {
  try {
    await initRecognizer();

    if (state.sourceMode === "url") {
      await startUrlStream();
      return;
    }

    await startDeviceCamera();
  } catch (error) {
    setStatus(`Camera error: ${error.message}`, "error");
  }
}

async function startDeviceCamera() {
  if (!navigator.mediaDevices?.getUserMedia) {
    throw new Error("This browser does not support camera access");
  }

  const deviceId = elements.cameraDeviceSelect.value;
  const videoConstraints = deviceId
    ? {
        deviceId: { exact: deviceId },
        width: { ideal: 1280 },
        height: { ideal: 720 }
      }
    : {
        width: { ideal: 1280 },
        height: { ideal: 720 },
        facingMode: "user"
      };

  state.cameraStream = await navigator.mediaDevices.getUserMedia({
    video: videoConstraints,
    audio: false
  });

  elements.cameraFeed.removeAttribute("src");
  elements.cameraFeed.srcObject = state.cameraStream;
  await elements.cameraFeed.play();
  await refreshCameraDevices();
  startRecognitionLoop("Camera running");
}

async function startUrlStream() {
  const streamUrl = elements.streamUrlInput.value.trim();
  if (!streamUrl) {
    throw new Error("Enter a stream URL first");
  }

  state.cameraStream = null;
  elements.cameraFeed.srcObject = null;
  elements.cameraFeed.crossOrigin = "anonymous";
  elements.cameraFeed.src = streamUrl;
  await elements.cameraFeed.play();
  startRecognitionLoop("URL stream running");
}

function startRecognitionLoop(message) {
  state.running = true;
  elements.startButton.disabled = true;
  elements.stopButton.disabled = false;
  setSourceControlsDisabled(true);
  elements.emptyState.classList.add("hidden");
  setStatus(message);
  requestAnimationFrame(detectFrame);
}

function stopCamera() {
  state.running = false;
  state.cameraStream?.getTracks().forEach((track) => track.stop());
  state.cameraStream = null;
  elements.cameraFeed.pause();
  elements.cameraFeed.srcObject = null;
  elements.cameraFeed.removeAttribute("src");
  elements.cameraFeed.load();
  elements.startButton.disabled = false;
  elements.stopButton.disabled = true;
  setSourceControlsDisabled(false);
  elements.emptyState.classList.remove("hidden");
  clearOverlay();
  setStatus("Stopped");
}

function clearOverlay() {
  const context = elements.overlay.getContext("2d");
  context.clearRect(0, 0, elements.overlay.width, elements.overlay.height);
}

function getBestGesture(results) {
  const gestures = results.gestures ?? [];
  const flat = gestures.flat();
  if (!flat.length) {
    return { name: "None", score: 0 };
  }

  return flat.reduce((best, item) => (item.score > best.score ? item : best), flat[0]);
}

function drawLandmarks(results) {
  const video = elements.cameraFeed;
  const canvas = elements.overlay;
  const context = canvas.getContext("2d");
  const width = video.videoWidth;
  const height = video.videoHeight;

  if (!width || !height) {
    return;
  }

  if (canvas.width !== width || canvas.height !== height) {
    canvas.width = width;
    canvas.height = height;
  }

  context.clearRect(0, 0, width, height);

  for (const landmarks of results.landmarks ?? []) {
    state.drawingUtils.drawConnectors(
      landmarks,
      GestureRecognizer.HAND_CONNECTIONS,
      { color: "#67b7a4", lineWidth: 3 }
    );
    state.drawingUtils.drawLandmarks(landmarks, {
      color: "#e1b858",
      lineWidth: 1,
      radius: 3
    });
  }
}

function detectStableCaption(gesture) {
  const minConfidence = Number(elements.confidenceInput.value);
  const stableFrames = Number(elements.stableFramesInput.value);
  const cooldown = Number(elements.cooldownInput.value);
  const now = performance.now();

  if (gesture.score < minConfidence || gesture.name === "None") {
    state.stableCount = 0;
    state.lastGesture = "None";
    elements.captionCandidate.textContent = "Waiting";
    return;
  }

  if (gesture.name === state.lastGesture) {
    state.stableCount += 1;
  } else {
    state.lastGesture = gesture.name;
    state.stableCount = 1;
  }

  const phrase = state.signMap[gesture.name] ?? gesture.name.replaceAll("_", " ");
  elements.captionCandidate.textContent = phrase;

  if (state.stableCount >= stableFrames && now - state.lastAppendAt >= cooldown) {
    appendPhrase(phrase);
    state.lastAppendAt = now;
    state.stableCount = 0;
  }
}

function detectFrame() {
  if (!state.running || !state.recognizer) {
    return;
  }

  let results;
  try {
    results = state.recognizer.recognizeForVideo(elements.cameraFeed, performance.now());
    drawLandmarks(results);
  } catch (error) {
    state.running = false;
    elements.startButton.disabled = false;
    elements.stopButton.disabled = false;
    setSourceControlsDisabled(false);
    setStatus(`Video cannot be processed: ${error.message}`, "error");
    return;
  }

  const gesture = getBestGesture(results);
  elements.gestureName.textContent = gesture.categoryName ?? gesture.name ?? "None";
  elements.gestureConfidence.textContent = formatPercent(gesture.score ?? 0);
  detectStableCaption({
    name: gesture.categoryName ?? "None",
    score: gesture.score ?? 0
  });

  requestAnimationFrame(detectFrame);
}

function copyTranscript() {
  navigator.clipboard
    .writeText(elements.brailleOutput.value)
    .then(() => setStatus("Transcript copied"))
    .catch((error) => setStatus(`Copy failed: ${error.message}`, "error"));
}

function downloadTranscript() {
  const blob = new Blob([elements.brailleOutput.value], { type: "text/plain" });
  const link = document.createElement("a");
  const stamp = new Date().toISOString().replaceAll(":", "-");
  link.href = URL.createObjectURL(blob);
  link.download = `signbridge-transcript-${stamp}.txt`;
  link.click();
  URL.revokeObjectURL(link.href);
}

function bindEvents() {
  elements.startButton.addEventListener("click", startCamera);
  elements.stopButton.addEventListener("click", stopCamera);
  elements.sourceModeSelect.addEventListener("change", updateSourceMode);
  elements.refreshCamerasButton.addEventListener("click", refreshCameraDevices);

  elements.flipButton.addEventListener("click", () => {
    state.mirrored = !state.mirrored;
    document.body.classList.toggle("mirrored", state.mirrored);
    elements.flipButton.setAttribute("aria-pressed", String(state.mirrored));
  });

  elements.focusButton.addEventListener("click", () => {
    elements.brailleOutput.focus();
    setStatus("Output focused");
  });

  elements.copyButton.addEventListener("click", copyTranscript);
  elements.downloadButton.addEventListener("click", downloadTranscript);
  elements.clearButton.addEventListener("click", () => {
    elements.brailleOutput.value = "";
    elements.liveRegion.textContent = "";
    setStatus("Transcript cleared");
  });

  elements.manualForm.addEventListener("submit", (event) => {
    event.preventDefault();
    appendPhrase(elements.manualPhrase.value);
    elements.manualPhrase.value = "";
    elements.brailleOutput.focus();
  });

  elements.confidenceInput.addEventListener("input", () => {
    elements.confidenceValue.textContent = formatPercent(Number(elements.confidenceInput.value));
  });

  elements.languagePackSelect.addEventListener("change", () => {
    applyLanguagePack(elements.languagePackSelect.value);
    setStatus("Language pack loaded");
  });

  elements.saveMapButton.addEventListener("click", saveSignMap);
  elements.resetMapButton.addEventListener("click", () => {
    localStorage.removeItem(customMapKey(state.activePackId));
    applyLanguagePack(state.activePackId, false);
    setStatus("Phrase map reset to pack default");
  });

  document.body.classList.toggle("mirrored", state.mirrored);
}

async function initApp() {
  await loadLanguagePacks();
  loadInitialPack();
  updateSourceMode();
  await refreshCameraDevices();
  bindEvents();
}

initApp();
