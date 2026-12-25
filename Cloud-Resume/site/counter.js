(async () => {
  const el = document.getElementById("count");
  try {
    // Count once per browser tab session; later reloads only read.
    const seen = sessionStorage.getItem("counted");
    const res = await fetch("/api/visits", { method: seen ? "GET" : "POST" });
    if (!res.ok) throw new Error(res.status);
    el.textContent = (await res.json()).visits;
    sessionStorage.setItem("counted", "1");
  } catch (err) {
    el.textContent = "unavailable";
    console.error(err);
  }
})();
