(function () {
  "use strict";

  var synth = window.speechSynthesis;
  var currentUtterance = null;
  var statusRegion = document.getElementById("a11y-status");
  var listenBtn = document.getElementById("listen-page-btn");
  var stopBtn = document.getElementById("stop-listen-btn");

  function announce(message) {
    if (statusRegion) {
      statusRegion.textContent = message;
    }
  }

  function getSpeakableText() {
    var main = document.getElementById("main-content");
    if (!main) {
      return document.title;
    }

    var speakables = main.querySelectorAll("[data-speakable]");
    var sourceText;

    if (speakables.length > 0) {
      sourceText = Array.prototype.map
        .call(speakables, function (element) {
          return element.innerText;
        })
        .join(" ");
    } else {
      sourceText = main.innerText;
    }

    return sourceText.replace(/\s+/g, " ").trim();
  }

  function supportsSpeech() {
    return "speechSynthesis" in window && "SpeechSynthesisUtterance" in window;
  }

  function stopSpeaking() {
    if (synth.speaking) {
      synth.cancel();
    }
    currentUtterance = null;
    announce("Reading stopped.");
    if (listenBtn) {
      listenBtn.setAttribute("aria-pressed", "false");
    }
  }

  function startSpeaking() {
    if (!supportsSpeech()) {
      announce("Text-to-speech is not supported in this browser.");
      return;
    }

    var text = getSpeakableText();
    if (!text) {
      announce("No content available to read aloud.");
      return;
    }

    stopSpeaking();

    currentUtterance = new SpeechSynthesisUtterance(text);
    currentUtterance.lang = document.documentElement.lang || "en";
    currentUtterance.rate = 1;
    currentUtterance.pitch = 1;

    currentUtterance.onstart = function () {
      announce("Reading page content aloud.");
      if (listenBtn) {
        listenBtn.setAttribute("aria-pressed", "true");
      }
    };

    currentUtterance.onend = function () {
      announce("Finished reading page content.");
      if (listenBtn) {
        listenBtn.setAttribute("aria-pressed", "false");
      }
    };

    currentUtterance.onerror = function () {
      announce("Unable to read content aloud.");
      if (listenBtn) {
        listenBtn.setAttribute("aria-pressed", "false");
      }
    };

    synth.speak(currentUtterance);
  }

  if (listenBtn) {
    listenBtn.addEventListener("click", function () {
      if (synth.speaking) {
        stopSpeaking();
      } else {
        startSpeaking();
      }
    });
  }

  if (stopBtn) {
    stopBtn.addEventListener("click", stopSpeaking);
  }

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && synth.speaking) {
      stopSpeaking();
    }
  });

  window.addEventListener("beforeunload", stopSpeaking);
})();
