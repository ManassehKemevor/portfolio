const icon = document.getElementById("menu-icon");
const links = document.getElementById("links");

icon.addEventListener("click", () => {
  if (getComputedStyle(links).display === "none") {
    icon.innerHTML = '<img src="image and icon/x.svg" alt="Menu">';
    links.style.display = "flex";
  } else {
    links.style.display = "none";
    icon.innerHTML = '<img src="image and icon/menu.svg" alt="Menu">';
  }
});
