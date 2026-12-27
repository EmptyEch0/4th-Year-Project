const $ = (id) => document.getElementById(id);

// Home: add or remove the security instruction in the example.
$("demo-toggle")?.addEventListener("click", (event) => {
  const adding = $("demo-added").hidden;
  $("demo-added").hidden = !adding;
  $("demo-before").hidden = adding;
  $("demo-after").hidden = !adding;
  event.currentTarget.textContent = adding ? "Remove it again" : "Add a security instruction";
});

// Try it
document.querySelectorAll("[data-example]").forEach((button) =>
  button.addEventListener("click", () => {
    $("task").value = button.textContent;
    $("task").focus();
  }));

const form = $("ask");
let results = {}; // way to ask -> { state: "loading" | "done" | "error", code, prompt, error }
let shown;

async function askGemini(task, style) {
  try {
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ task, style }),
    });
    const data = await response.json();
    return { state: response.ok ? "done" : "error", ...data };
  } catch {
    return { state: "error", error: "Can't reach the app. Check that app.py is still running." };
  }
}

function show(style) {
  shown = style;
  const { state, code, prompt, error } = results[style];
  $("empty").hidden = state === "done";
  $("empty").textContent = error ?? "Writing the code…";
  $("empty").classList.toggle("message", state === "error");
  $("answer").hidden = state !== "done";
  $("code").textContent = code ?? "";
  $("sent").textContent = prompt ?? "";
  for (const tab of $("tabs").children) {
    const selected = tab.dataset.style === style;
    tab.setAttribute("aria-selected", selected);
    tab.tabIndex = selected ? 0 : -1;
    tab.dataset.state = results[tab.dataset.style]?.state;
  }
}

async function run(styles) {
  const task = $("task").value.trim();
  $("message").textContent = task ? "" : "Describe the code you want first.";
  if (!task) return;
  const buttons = form.querySelectorAll(".actions button");
  buttons.forEach((button) => { button.disabled = true; });
  $("status").textContent = "Writing the code";
  results = Object.fromEntries(styles.map((style) => [style, { state: "loading" }]));
  $("tabs").hidden = styles.length === 1;
  show(picked());
  $("output").scrollIntoView({ block: "nearest" });
  await Promise.all(styles.map(async (style) => {
    results[style] = await askGemini(task, style);
    show(shown); // refresh whichever tab is open
  }));
  $("status").textContent = "Finished";
  buttons.forEach((button) => { button.disabled = false; });
}

const picked = () => new FormData(form).get("style");

form?.addEventListener("submit", (event) => { event.preventDefault(); run([picked()]); });
$("compare")?.addEventListener("click", () => run([...$("tabs").children].map((tab) => tab.dataset.style)));

$("tabs")?.addEventListener("click", (event) => {
  if (event.target.dataset.style) show(event.target.dataset.style);
});
$("tabs")?.addEventListener("keydown", (event) => {
  const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
  if (!step) return;
  const tabs = [...$("tabs").children];
  const next = tabs[(tabs.indexOf(event.target) + step + tabs.length) % tabs.length];
  show(next.dataset.style);
  next.focus();
});

$("copy")?.addEventListener("click", async (event) => {
  const button = event.currentTarget;
  try {
    await navigator.clipboard.writeText($("code").textContent);
    button.textContent = "Copied";
  } catch {
    getSelection().selectAllChildren($("code"));
    button.textContent = "Press Ctrl+C";
  }
  setTimeout(() => { button.textContent = "Copy code"; }, 2000);
});
