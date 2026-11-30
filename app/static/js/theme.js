// Seleciona o botão de alternar tema
const themeToggle = document.querySelector("#theme-toggle");

// Recupera o tema salvo no navegador
const savedTheme = localStorage.getItem("theme") || "dark";

// Aplica o tema inicial
document.documentElement.setAttribute("data-theme", savedTheme);

// Função para atualizar o ícone
function updateThemeIcon(theme) {
  if (!themeToggle) return;

  themeToggle.textContent = theme === "dark" ? "☀️" : "🌙";
}

// Atualiza o ícone inicial
updateThemeIcon(savedTheme);

// Verifica se o botão existe na página
if (themeToggle) {
  themeToggle.addEventListener("click", function () {
    const currentTheme = document.documentElement.getAttribute("data-theme");

    const newTheme = currentTheme === "dark" ? "light" : "dark";

    // Aplica o novo tema
    document.documentElement.setAttribute("data-theme", newTheme);

    // Salva a preferência
    localStorage.setItem("theme", newTheme);

    // Atualiza o ícone
    updateThemeIcon(newTheme);
  });
}
