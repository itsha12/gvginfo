import { loadData, installTooltips } from "./core.js";
import { renderHome } from "./pages/home.js";
import { renderReport } from "./pages/report.js";
import { renderSkills } from "./pages/skills.js";
import { renderModel } from "./pages/knowledge.js";
import { renderSettings } from "./pages/settings.js";
import { renderBuilds } from "./pages/builds.js";
import { renderPlayers } from "./pages/players.js";
import { renderSchedule } from "./pages/schedule.js";
import { renderGuilds } from "./pages/guilds.js";
import { renderPerson, renderCharacter } from "./pages/profile.js";
import { renderSituations } from "./pages/situations.js";

const routes = { "": renderSchedule, schedule: renderSchedule, matches: renderHome, home: renderHome, report: renderReport, guilds: renderGuilds, builds: renderBuilds, players: renderPlayers, player: renderPerson, character: renderCharacter, skills: renderSkills, model: renderModel, situations: renderSituations, settings: renderSettings };
const view = document.getElementById("view");

function route() {
  const [, page = "", ...rest] = location.hash.replace(/^#/, "").split("/");
  document.querySelectorAll(".top nav a").forEach((a) => {
    const target = a.getAttribute("href").replace(/^#\//, "");
    const here = page === "schedule" ? "" : page === "home" ? "matches" : page === "player" || page === "character" ? "players" : page === "report" ? "matches" : page;
    if (target === here) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
  });
  (routes[page] || renderSchedule)(view, rest.map(decodeURIComponent));
  view.focus({ preventScroll: true });
}

(async () => {
  try {
    await loadData();
  } catch (e) {
    view.innerHTML = `<div class="empty-state">The skill data didn't load (${e.message}). Check that data/skills.json is in the repository.</div>`;
    return;
  }
  installTooltips();
  addEventListener("hashchange", route);
  route();
})();
