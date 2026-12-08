const button = document.getElementById("guideBtn");
const result = document.getElementById("result");

button.addEventListener("click", async () => {
  const situation = document.getElementById("situation").value.trim();
  const language = document.getElementById("language").value;
  if (!situation) {
    result.innerHTML = '<div class="error">Please describe your situation first.</div>';
    return;
  }
  button.disabled = true;
  button.textContent = "Understanding...";
  result.innerHTML = "";
  try {
    const response = await fetch("/api/guide", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({situation, language})
    });
    const data = await response.json();
    if (!data.matched) {
      result.innerHTML = `<div class="error">${escapeHtml(data.message)}</div>`;
      return;
    }
    const steps = data.steps.map(step =>
      `<li><strong>${escapeHtml(step.title)}</strong><span>${escapeHtml(step.detail)}</span></li>`
    ).join("");
    result.innerHTML = `
      <div class="journey-head">
        <h2>${escapeHtml(data.title)}</h2>
        <p>${escapeHtml(data.summary)}</p>
      </div>
      <ol class="steps">${steps}</ol>
      <div class="notice">${escapeHtml(data.notice)}</div>`;
  } catch (error) {
    result.innerHTML = '<div class="error">Could not connect to the local prototype. Check that the Flask server is running.</div>';
  } finally {
    button.disabled = false;
    button.innerHTML = 'Find my next step <span>→</span>';
  }
});

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, ch => ({
    "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#039;"
  })[ch]);
}
