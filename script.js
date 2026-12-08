const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const sendBtn = document.getElementById("sendBtn");
const welcome = document.getElementById("welcome");
let busy = false;

function addMessage(role, text) {
  if (welcome) welcome.remove();
  const row = document.createElement("div");
  row.className = `message ${role}`;
  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = role === "user" ? "●" : "✦";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  row.append(avatar, bubble);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
  return row;
}
function showTyping() {
  if (welcome) welcome.remove();
  const row = document.createElement("div");
  row.className = "message typing";
  row.innerHTML = '<div class="avatar">✦</div><div class="bubble"><i></i><i></i><i></i></div>';
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
  return row;
}
async function sendMessage(text) {
  if (busy || !text.trim()) return;
  busy = true;
  sendBtn.disabled = true;
  addMessage("user", text.trim());
  input.value = "";
  input.style.height = "auto";
  const typing = showTyping();
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: text.trim()})
    });
    const data = await response.json();
    typing.remove();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    addMessage("assistant", data.reply);
  } catch (error) {
    typing.remove();
    addMessage("assistant", `Sorry, I couldn't complete that request. ${error.message}`);
  } finally {
    busy = false;
    sendBtn.disabled = false;
    input.focus();
  }
}
form.addEventListener("submit", e => { e.preventDefault(); sendMessage(input.value); });
input.addEventListener("keydown", e => {
  if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); form.requestSubmit(); }
});
input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = Math.min(input.scrollHeight, 140) + "px";
});
document.querySelectorAll(".suggestion").forEach(btn =>
  btn.addEventListener("click", () => sendMessage(btn.dataset.prompt))
);
document.getElementById("newChatBtn").addEventListener("click", async () => {
  if (busy) return;
  try { await fetch("/api/clear", {method: "POST"}); } catch (_) {}
  messages.innerHTML = "";
  const panel = document.createElement("div");
  panel.className = "welcome";
  panel.innerHTML = '<div class="welcome-symbol">✦</div><p class="welcome-kicker">FRESH START</p><h2>What would you like<br>to explore today?</h2><p class="welcome-copy">Your new conversation is ready. Ask me anything.</p>';
  messages.appendChild(panel);
  input.focus();
});
