const API_URL = window.location.origin;
const form = document.getElementById("planForm");
const notice = document.getElementById("notice");
const historyList = document.getElementById("historyList");
const comparison = document.getElementById("comparison");
const recommendation = document.getElementById("recommendation");
let historyItems = [];

function showNotice(message, isError = false) {
  notice.textContent = message;
  notice.className = isError ? "notice error mt-3" : "notice mt-3";
  notice.hidden = false;
}

function formatDuration(minutes) {
  const hours = Math.floor(minutes / 60);
  const rest = minutes % 60;
  return hours > 0 ? `${hours} jam ${rest} menit` : `${rest} menit`;
}

function renderResults(data) {
  document.getElementById("resultSubtitle").textContent =
    `Kuliah ${data.jam_kuliah} · Jarak ${data.jarak_km} km`;
  document.getElementById("bufferBadge").textContent =
    `Buffer ${data.buffer_menit} menit`;

  const rec = data.rekomendasi;
  recommendation.className = "recommendation";
  recommendation.innerHTML = `
    <div class="rec-label">${rec.label}</div>
    <div class="rec-name">${rec.moda} · ${rec.status}</div>
    <div class="rec-time">${rec.jam_berangkat}</div>
    <div class="rec-detail">Waktu berangkat yang disarankan · Total durasi ${formatDuration(rec.total_durasi_menit)}</div>
  `;

  comparison.innerHTML = data.perbandingan.map(item => {
    if (!item.tersedia) {
      return `<div class="mode-card">
        <div><div class="mode-name">${item.moda}</div><div class="mode-meta">${item.alasan}</div></div>
        <div class="mode-status unavailable">Tidak tersedia</div>
      </div>`;
    }
    const isBest = item.moda === rec.moda;
    const statusClass = item.status === "Waspada" ? "warning" : item.status === "Berisiko" ? "danger" : "";
    return `<div class="mode-card ${isBest ? "best" : ""}">
      <div>
        <div class="mode-name">${item.moda} ${isBest ? "★" : ""}</div>
        <div class="mode-meta">Tempuh ${item.waktu_tempuh_menit} mnt · Tunggu ${item.waktu_tunggu_menit} mnt · Parkir ${item.parkir_antre_menit} mnt</div>
        <span class="mode-status ${statusClass}">${item.status}</span>
      </div>
      <div class="mode-time">${item.jam_berangkat}<small>Total ${item.total_durasi_menit} menit</small></div>
    </div>`;
  }).join("");
}

function renderHistory() {
  if (!historyItems.length) {
    historyList.innerHTML = '<p class="muted mb-0">Belum ada riwayat pada sesi ini.</p>';
    return;
  }
  historyList.innerHTML = historyItems.map(item => `
    <div class="history-item">
      <div><strong>${item.rekomendasi.moda}</strong><div class="muted">Kuliah ${item.jam_kuliah} · ${item.jarak_km} km</div></div>
      <div class="text-end"><strong>${item.rekomendasi.jam_berangkat}</strong><div class="muted">Waktu berangkat</div></div>
    </div>
  `).join("");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const button = document.getElementById("submitButton");
  const payload = {
    jam_kuliah: document.getElementById("jam_kuliah").value,
    jarak_km: Number(document.getElementById("jarak_km").value),
    waktu_parkir_antre_menit: Number(document.getElementById("parkir").value),
    jenis_hari: document.getElementById("jenis_hari").value,
    kondisi_jalan: document.getElementById("kondisi_jalan").value
  };

  button.disabled = true;
  button.textContent = "Menghitung...";
  try {
    const response = await fetch(`${API_URL}/api/berangkat/rencana`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) {
      const detail = result.detail || "Permintaan tidak dapat diproses.";
      throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
    }
    renderResults(result);
    historyItems.unshift(result);
    renderHistory();
    showNotice("Rencana keberangkatan berhasil dihitung.");
  } catch (error) {
    showNotice(error.message.includes("Failed to fetch")
      ? "Tidak dapat terhubung ke server BerangkatKu."
      : error.message, true);
  } finally {
    button.disabled = false;
    button.innerHTML = '<i class="bi bi-calculator me-2"></i>Hitung Waktu Berangkat';
  }
});
