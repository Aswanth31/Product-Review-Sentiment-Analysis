const reviewInput = document.getElementById("review");
const charCount = document.getElementById("charCount");
const errorBox = document.getElementById("error");
reviewInput.addEventListener("input", () => charCount.textContent = `${reviewInput.value.length} / 2000`);

function setExample(text) {
  reviewInput.value = text;
  charCount.textContent = `${text.length} / 2000`;
  errorBox.textContent = "";
  reviewInput.focus();
}

async function analyzeReview() {
  const review = reviewInput.value.trim();
  errorBox.textContent = "";
  if (review.length < 3) {
    errorBox.textContent = "Please enter a product review with at least 3 characters.";
    reviewInput.focus();
    return;
  }
  const button = document.getElementById("analyzeBtn");
  button.disabled = true;
  button.innerHTML = "Analyzing review…";
  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({review})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Prediction failed.");
    showResult(data);
  } catch (error) {
    errorBox.textContent = error.message;
  } finally {
    button.disabled = false;
    button.innerHTML = 'Analyze sentiment <span>→</span>';
  }
}

function showResult(data) {
  document.getElementById("emptyState").hidden = true;
  document.getElementById("resultContent").hidden = false;
  const positive = data.sentiment === "positive";
  const label = document.getElementById("sentimentLabel");
  label.textContent = positive ? "Positive" : "Negative";
  label.className = "sentiment-label" + (positive ? "" : " negative");
  const icon = document.getElementById("sentimentIcon");
  icon.textContent = positive ? "✓" : "!";
  icon.className = "result-icon" + (positive ? "" : " negative");
  document.getElementById("confidence").textContent = `${data.confidence}%`;
  const bar = document.getElementById("confidenceBar");
  bar.style.width = `${data.confidence}%`;
  bar.className = positive ? "" : "negative";
  document.getElementById("positive").textContent = `${data.positive}%`;
  document.getElementById("negative").textContent = `${data.negative}%`;
}
