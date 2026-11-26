const menu = document.querySelector(".menu-toggle");
const links = document.querySelector("#main-nav");

function setMenuOpen(open) {
  menu.setAttribute("aria-expanded", String(open));
  links.classList.toggle("is-open", open);
}

menu.closest(".navigation").classList.add("menu-ready");
menu.addEventListener("click", () => setMenuOpen(menu.getAttribute("aria-expanded") !== "true"));
links.addEventListener("click", (event) => {
  if (event.target.closest("a")) setMenuOpen(false);
});
menu.closest(".navigation").addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
    setMenuOpen(false);
    menu.focus();
  }
});

const previewForm = document.querySelector("[data-preview-form]");
if (previewForm) {
  const status = previewForm.querySelector("[role='status']");
  previewForm.addEventListener("submit", (event) => {
    event.preventDefault();
    status.hidden = false;
  });
  previewForm.querySelector("[type='submit']").disabled = false;
}
