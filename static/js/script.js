/**
 * AI Chat - client-side application logic.
 *
 * Responsibilities:
 *  - Send user messages to /api/chat and stream the assistant's reply
 *  - Render Markdown + syntax-highlighted code in messages
 *  - Manage the empty state, typing indicator, auto-scroll, auto-resize
 *  - Copy-to-clipboard, clear-chat, and dark/light theme toggling
 *
 * No external framework is used - plain DOM APIs keep the project easy to
 * read and modify for beginners.
 */
(() => {
  "use strict";

  // ---------- DOM references ----------
  const chatForm = document.getElementById("chat-form");
  const messageInput = document.getElementById("message-input");
  const sendBtn = document.getElementById("send-btn");
  const messagesEl = document.getElementById("messages");
  const emptyState = document.getElementById("empty-state");
  const chatWindow = document.getElementById("chat-window");
  const clearChatBtn = document.getElementById("clear-chat-btn");
  const newChatBtn = document.getElementById("new-chat-btn");
  const errorBanner = document.getElementById("error-banner");
  const errorText = document.getElementById("error-text");
  const errorDismiss = document.getElementById("error-dismiss");
  const themeToggle = document.getElementById("theme-toggle");
  const themeIcon = document.getElementById("theme-icon");
  const themeLabel = document.getElementById("theme-label");
  const messageTemplate = document.getElementById("message-template");

  let isStreaming = false;

  // ---------- Markdown / syntax highlighting configuration ----------
  if (window.marked) {
    marked.setOptions({
      breaks: true,
      gfm: true,
      highlight: undefined, // we highlight manually after render (marked v12 API)
    });
  }

  function renderMarkdown(rawText) {
    if (!window.marked) return escapeHtml(rawText);
    try {
      return marked.parse(rawText);
    } catch (err) {
      console.error("Markdown render error:", err);
      return escapeHtml(rawText);
    }
  }

  function escapeHtml(str) {
    const div = document.createElement("div");
    div.textContent = str;
    return div.innerHTML;
  }

  function highlightCodeBlocks(container) {
    if (!window.hljs) return;
    container.querySelectorAll("pre code").forEach((block) => {
      hljs.highlightElement(block);
    });
  }

  // ---------- Theme (dark/light mode) ----------
  function initTheme() {
    const saved = localStorage.getItem("ai-chat-theme") || "dark";
    applyTheme(saved);
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("ai-chat-theme", theme);
    const isDark = theme === "dark";
    themeIcon.textContent = isDark ? "🌙" : "☀️";
    themeLabel.textContent = isDark ? "Dark Mode" : "Light Mode";
  }

  themeToggle.addEventListener("click", () => {
    const current = document.documentElement.getAttribute("data-theme");
    applyTheme(current === "dark" ? "light" : "dark");
  });

  // ---------- Auto-resize the textarea ----------
  function autoResize() {
    messageInput.style.height = "auto";
    messageInput.style.height = Math.min(messageInput.scrollHeight, 200) + "px";
  }
  messageInput.addEventListener("input", autoResize);

  messageInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      chatForm.requestSubmit();
    }
  });

  // ---------- Empty state / auto-scroll helpers ----------
  function hideEmptyState() {
    emptyState.classList.add("hidden");
  }

  function scrollToBottom() {
    chatWindow.scrollTop = chatWindow.scrollHeight;
  }

  // ---------- Error banner ----------
  function showError(message) {
    errorText.textContent = message;
    errorBanner.classList.remove("hidden");
  }

  function hideError() {
    errorBanner.classList.add("hidden");
  }

  errorDismiss.addEventListener("click", hideError);

  // ---------- Message rendering ----------
  /**
   * Creates and appends a new message bubble to the DOM.
   * @param {"user"|"assistant"} role
   * @param {string} initialText
   * @returns {{ el: HTMLElement, contentEl: HTMLElement }}
   */
  function appendMessage(role, initialText = "") {
    hideEmptyState();

    const fragment = messageTemplate.content.cloneNode(true);
    const messageEl = fragment.querySelector(".message");
    const avatarEl = fragment.querySelector(".message-avatar");
    const roleEl = fragment.querySelector(".message-role");
    const contentEl = fragment.querySelector(".message-content");
    const copyBtn = fragment.querySelector(".copy-btn");

    messageEl.classList.add(role);
    avatarEl.textContent = role === "user" ? "U" : "AI";
    roleEl.textContent = role === "user" ? "You" : "Assistant";
    contentEl.innerHTML = renderMarkdown(initialText);

    copyBtn.addEventListener("click", () => {
      const raw = contentEl.getAttribute("data-raw") || contentEl.textContent;
      navigator.clipboard
        .writeText(raw)
        .then(() => {
          copyBtn.classList.add("copied");
          const label = copyBtn.querySelector("span");
          const original = label.textContent;
          label.textContent = "Copied!";
          setTimeout(() => {
            copyBtn.classList.remove("copied");
            label.textContent = original;
          }, 1500);
        })
        .catch((err) => console.error("Copy failed:", err));
    });

    contentEl.setAttribute("data-raw", initialText);
    messagesEl.appendChild(fragment);
    scrollToBottom();
    return { el: messageEl, contentEl };
  }

  function updateMessageContent(contentEl, fullText, { streaming = false } = {}) {
    contentEl.setAttribute("data-raw", fullText);
    contentEl.innerHTML = renderMarkdown(fullText);
    if (streaming) {
      contentEl.classList.add("cursor-blink");
    } else {
      contentEl.classList.remove("cursor-blink");
      highlightCodeBlocks(contentEl);
    }
    scrollToBottom();
  }

  function showTypingIndicator(contentEl) {
    contentEl.innerHTML =
      '<div class="typing-indicator"><span></span><span></span><span></span></div>';
  }

  // ---------- Sending a message & streaming the response ----------
  async function sendMessage(text) {
    isStreaming = true;
    sendBtn.disabled = true;
    hideError();

    appendMessage("user", text);

    const { contentEl } = appendMessage("assistant", "");
    showTypingIndicator(contentEl);

    let fullReply = "";
    let firstChunkReceived = false;

    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text }),
      });

      if (!response.ok) {
        const errBody = await response.json().catch(() => ({}));
        throw new Error(errBody.error || `Server error (${response.status})`);
      }
      if (!response.body) {
        throw new Error("Streaming is not supported by this browser.");
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder("utf-8");
      let buffer = "";

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });

        // Server-Sent-Events-style frames are separated by a blank line.
        const frames = buffer.split("\n\n");
        buffer = frames.pop(); // keep the last (possibly incomplete) frame

        for (const frame of frames) {
          const line = frame.trim();
          if (!line.startsWith("data:")) continue;
          const jsonStr = line.slice("data:".length).trim();
          if (!jsonStr) continue;

          let payload;
          try {
            payload = JSON.parse(jsonStr);
          } catch (err) {
            console.error("Failed to parse SSE payload:", jsonStr, err);
            continue;
          }

          if (payload.error) {
            throw new Error(payload.error);
          }

          if (payload.delta) {
            if (!firstChunkReceived) {
              firstChunkReceived = true;
            }
            fullReply += payload.delta;
            updateMessageContent(contentEl, fullReply, { streaming: true });
          }

          if (payload.done) {
            updateMessageContent(contentEl, fullReply, { streaming: false });
          }
        }
      }

      if (!firstChunkReceived) {
        // Stream closed with no content and no explicit error.
        throw new Error("No response received from the AI service.");
      }
    } catch (err) {
      console.error("Chat request failed:", err);
      if (!fullReply) {
        contentEl.innerHTML =
          '<em style="color: var(--text-muted);">Failed to generate a response.</em>';
      } else {
        updateMessageContent(contentEl, fullReply, { streaming: false });
      }
      showError(err.message || "Something went wrong. Please try again.");
    } finally {
      isStreaming = false;
      sendBtn.disabled = false;
    }
  }

  // ---------- Form submit ----------
  chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    if (isStreaming) return;

    const text = messageInput.value.trim();
    if (!text) return;

    messageInput.value = "";
    autoResize();
    sendMessage(text);
  });

  // ---------- Clear chat ----------
  async function clearChat() {
    try {
      await fetch("/api/clear", { method: "POST" });
    } catch (err) {
      console.error("Failed to clear server-side history:", err);
    }
    messagesEl.innerHTML = "";
    emptyState.classList.remove("hidden");
    hideError();
  }

  clearChatBtn.addEventListener("click", clearChat);
  newChatBtn.addEventListener("click", clearChat);

  // ---------- Init ----------
  initTheme();
  autoResize();
  messageInput.focus();
})();
