// EMMETT AI chat page: sends the conversation to /api/chat and shows replies.
const form = document.getElementById("chat-form");
const input = document.getElementById("prompt");
const sendButton = document.getElementById("send");
const list = document.getElementById("messages");
const history = [];

document.getElementById("year").textContent = new Date().getFullYear();

function addMessage(role, text, extraClass) {
  const article = document.createElement("article");
  article.className = `message ${role}${extraClass ? " " + extraClass : ""}`;
  const p = document.createElement("p");
  p.textContent = text; // textContent avoids injecting HTML from replies
  article.appendChild(p);
  list.appendChild(article);
  list.scrollTop = list.scrollHeight;
  return article;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text) return;

  addMessage("user", text);
  history.push({ role: "user", content: text });
  input.value = "";
  sendButton.disabled = true;
  const pending = addMessage("assistant", "Thinking…", "pending");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ messages: history }),
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Something went wrong.");
    pending.remove();
    addMessage("assistant", data.reply);
    history.push({ role: "assistant", content: data.reply });
  } catch (err) {
    pending.remove();
    history.pop(); // drop the unanswered question so the user can retry
    addMessage("assistant", String(err.message || err), "error");
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
});

input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});
