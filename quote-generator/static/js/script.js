const $ = (id) => document.getElementById(id);
let current = "";

async function loadQuote() {
  $("new-btn").disabled = $("copy-btn").disabled = true;
  $("loader").hidden = false;
  $("quote").hidden = $("author").hidden = true;
  $("message").textContent = "";
  try {
    const data = await (await fetch("/api/quote")).json();
    if (data.quote) {
      $("quote").textContent = data.quote;
      $("author").textContent = data.author;
      current = `"${data.quote}" - ${data.author}`;
    } else {
      $("quote").textContent = "No quote to show yet.";
      $("author").textContent = "";
      current = "";
    }
    $("message").textContent = data.message || "";
  } catch {
    $("message").textContent = "Cannot reach the server. Check that app.py is running.";
  }
  $("loader").hidden = true;
  $("quote").hidden = $("author").hidden = false;
  $("new-btn").disabled = false;
  $("copy-btn").disabled = !current;
  loadHistory();
}

async function loadHistory() {
  try {
    const response = await fetch("/api/history");
    if (!response.ok) throw new Error();
    const rows = await response.json();
    $("empty").hidden = rows.length > 0;
    $("history").replaceChildren(...rows.map((row) => {
      const card = document.createElement("article");
      card.className = "card";
      // SQLite stores UTC; this converts it to your local time
      const when = new Date(row.fetched_at.replace(" ", "T") + "Z").toLocaleString();
      [["p", row.quote], ["strong", row.author], ["time", when]].forEach(([tag, text]) => {
        const el = document.createElement(tag);
        el.textContent = text; // textContent keeps API text safe
        card.append(el);
      });
      return card;
    }));
  } catch {
    $("message").textContent = "History could not be loaded.";
  }
}

$("new-btn").addEventListener("click", loadQuote);
$("copy-btn").addEventListener("click", async () => {
  const label = $("copy-btn").querySelector("span");
  try {
    await navigator.clipboard.writeText(current);
    label.textContent = "Copied";
  } catch {
    label.textContent = "Copy failed";
  }
  setTimeout(() => (label.textContent = "Copy"), 1500);
});
loadQuote();
