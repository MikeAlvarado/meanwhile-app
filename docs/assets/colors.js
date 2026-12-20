// The sixteen colors of a limit: the band takes the one that is touched.
const band = document.getElementById("color"), shown = band.querySelector(".now b");
band.querySelector(".sw").addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  band.querySelectorAll(".sw button").forEach((other) => other.setAttribute("aria-pressed", other === button));
  band.style.setProperty("--s", button.style.getPropertyValue("--c"));
  band.style.setProperty("--i", button.style.getPropertyValue("--k"));
  shown.textContent = button.dataset.n;
});
