import { useEffect, useState } from "react";
import DashboardPage from "./pages/dashboard/DashboardPage.jsx";
import LoginPage from "./pages/login/LoginPage.jsx";
import ThemeToggle from "./ThemeToggle.jsx";

function useRoute() {
  const [path, setPath] = useState(window.location.pathname);
  useEffect(() => {
    const onPopState = () => setPath(window.location.pathname);
    window.addEventListener("popstate", onPopState);
    return () => window.removeEventListener("popstate", onPopState);
  }, []);
  const navigate = (nextPath, replace = false) => {
    window.history[replace ? "replaceState" : "pushState"]({}, "", nextPath);
    setPath(nextPath);
  };
  return [path, navigate];
}

export default function App() {
  const [path, navigate] = useRoute();
  const [theme, setTheme] = useState(() => window.localStorage.getItem("profiles-theme") || "light");
  useEffect(() => { document.documentElement.dataset.theme = theme; }, [theme]);
  function toggleTheme() {
    setTheme((current) => {
      const next = current === "dark" ? "light" : "dark";
      window.localStorage.setItem("profiles-theme", next);
      return next;
    });
  }
  const [authenticated, setAuthenticated] = useState(() => window.sessionStorage.getItem("profiles-authenticated") === "true");
  useEffect(() => {
    const pageName = path === "/dashboard" || (path === "/" && authenticated) ? "Dashboard" : "Login";
    document.title = `PeopleLedger | ${pageName}`;
  }, [path, authenticated]);
  useEffect(() => {
    if (path === "/dashboard" && !authenticated) navigate("/login", true);
    else if (path === "/login" && authenticated) navigate("/dashboard", true);
    else if (path !== "/login" && path !== "/dashboard") navigate(authenticated ? "/dashboard" : "/login", true);
  }, [path, authenticated]);
  function login() {
    setAuthenticated(true);
    navigate("/dashboard", true);
  }
  function logout() {
    window.sessionStorage.removeItem("profiles-authenticated");
    setAuthenticated(false);
    navigate("/login", true);
  }
  if ((path === "/dashboard" || path === "/") && !authenticated) return null;
  if (path === "/dashboard" || (path === "/" && authenticated)) return <DashboardPage onLogout={logout} theme={theme} onToggleTheme={toggleTheme} />;
  if (authenticated) return null;
  return <LoginPage onLogin={login} theme={theme} onToggleTheme={toggleTheme} />;
}

