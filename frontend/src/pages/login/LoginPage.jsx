import { useState } from "react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { faArrowRight, faCircle, faCircleExclamation, faLock } from "@fortawesome/free-solid-svg-icons";
import "./LoginPage.css";
import ThemeToggle from "../../ThemeToggle.jsx";

const CREDENTIALS = { username: "admin", password: "admin123" };

export default function LoginPage({ onLogin, theme, onToggleTheme }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  function submit(event) {
    event.preventDefault();
    if (!username.trim() || !password) {
      setError("Enter both your username and password.");
      return;
    }
    setSubmitting(true);
    if (username.trim() === CREDENTIALS.username && password === CREDENTIALS.password) {
      window.sessionStorage.setItem("profiles-authenticated", "true");
      onLogin();
    } else {
      setError("Invalid username or password. Please try again.");
      setSubmitting(false);
    }
  }

  return (
    <main className="login-layout">
      <section className="login-aside">
        <a className="brand brand-light-on-dark" href="/login"><span className="brand-mark">P</span><span>People<span className="brand-muted">Ledger</span></span></a>
        <div className="aside-message">
          <span className="aside-kicker">PROFILE MANAGEMENT</span>
          <h1>Good work<br />starts with<br /><em>good people.</em></h1>
          <p>A clear view of your people, their experience, and the work they do.</p>
        </div>
        <div className="aside-footer"><span className="aside-line" />Synthetic profile workspace <FontAwesomeIcon icon={faCircle} className="footer-separator" /> 2026</div>
        <div className="aside-orb orb-one" /><div className="aside-orb orb-two" />
      </section>
      <section className="login-main">
        <ThemeToggle theme={theme} onToggle={onToggleTheme} />
        <div className="login-card-wrap">
          <div className="mobile-brand"><span className="brand-mark">P</span><span>People<span className="brand-muted">Ledger</span></span></div>
          <div className="login-heading"><span className="eyebrow">WELCOME BACK</span><h2>Sign in to your account</h2><p>Enter your details to continue to your workspace.</p></div>
          <form className="login-form" onSubmit={submit} noValidate>
            <label htmlFor="username">Username</label>
            <input id="username" name="username" autoComplete="username" autoFocus value={username} onChange={(event) => { setUsername(event.target.value); setError(""); }} placeholder="Enter your username" aria-describedby={error ? "login-error" : undefined} />
            <label htmlFor="password">Password</label>
            <input id="password" name="password" type="password" autoComplete="current-password" value={password} onChange={(event) => { setPassword(event.target.value); setError(""); }} placeholder="Enter your password" aria-describedby={error ? "login-error" : undefined} />
            {error && <p className="form-error" id="login-error" role="alert"><FontAwesomeIcon icon={faCircleExclamation} aria-hidden="true" />{error}</p>}
            <button className="primary-button login-button" type="submit" disabled={submitting}>{submitting ? "Signing in..." : "Sign in"}<FontAwesomeIcon icon={faArrowRight} aria-hidden="true" /></button>
          </form>
          {/* <p className="demo-note"><FontAwesomeIcon className="lock-icon" icon={faLock} aria-hidden="true" />Demo access <code>admin</code> / <code>admin123</code></p>
          <p className="login-legal">This prototype uses demo credentials and synthetic data only.</p> */}
        </div>
      </section>
    </main>
  );
}

