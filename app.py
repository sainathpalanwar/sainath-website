
 
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sainath Palanwar | Interactive Resume</title>
<style>
:root {
 --bg:#0b1120; --card:#151f32; --text:#f1f5f9;
 --muted:#a8b5ca; --accent:#60a5fa; --border:#263449;
}
body.light {
 --bg:#f1f5f9; --card:#ffffff; --text:#172033;
 --muted:#526078; --accent:#2563eb; --border:#dce3ed;
}
* {box-sizing:border-box;scroll-behavior:smooth}
body {
 margin:0;background:var(--bg);color:var(--text);
 font-family:Arial,sans-serif;transition:.3s;
}
nav {
 position:sticky;top:0;background:var(--card);
 padding:15px 5%;display:flex;justify-content:space-between;
 align-items:center;border-bottom:1px solid var(--border);
 z-index:10;gap:10px;
}
nav a {color:var(--muted);text-decoration:none;margin:0 7px;font-size:13px}
button {
 background:var(--accent);color:white;border:0;
 border-radius:9px;padding:11px 15px;cursor:pointer;
}
.container {max-width:1050px;margin:auto;padding:30px 20px}
.hero {
 padding:65px 30px;background:var(--card);
 border:1px solid var(--border);border-radius:20px;
 text-align:center;
}
.hero h1 {font-size:clamp(30px,6vw,55px);margin:15px 0}
.hero h2 {color:var(--accent)}
.tag {
 display:inline-block;background:var(--border);
 color:var(--accent);padding:8px 13px;
 border-radius:20px;margin:5px;font-size:13px;
}
.stats {display:flex;justify-content:center;gap:35px;margin:30px 0}
.stat strong {display:block;font-size:27px;color:var(--accent)}
section {margin-top:55px;scroll-margin-top:80px}
h3 {font-size:25px}
.card {
 background:var(--card);border:1px solid var(--border);
 border-radius:15px;padding:23px;margin:15px 0;
}
.card h4 {color:var(--accent);margin-bottom:8px}
p,li {color:var(--muted);line-height:1.7}
.skill {margin:20px 0}
.bar {height:9px;background:var(--border);border-radius:10px;overflow:hidden}
.fill {height:100%;background:var(--accent);width:0;transition:width 1.3s}
footer {text-align:center;padding:40px;color:var(--muted)}
a {color:var(--accent)}
@media(max-width:650px) {
 nav {flex-wrap:wrap}
 nav a {margin:4px}
 .stats {gap:18px}
 .container {padding:20px 14px}
}
@media print {
 nav,button {display:none!important}
 body {background:white;color:black}
 .card,.hero {border:1px solid #ddd;break-inside:avoid}
 p,li {color:#333}
}
</style>
</head>
<body>

<nav>
 <strong>SAINATH.</strong>
 <div>
  <a href="#about">About</a>
  <a href="#experience">Experience</a>
  <a href="#skills">Skills</a>
  <a href="#education">Education</a>
  <button onclick="toggleTheme()">☀ / ☾</button>
 </div>
</nav>

<div class="container">

<header class="hero">
 <span class="tag">SOFTWARE DEVELOPER</span>
 <h1>Sainath Palanwar</h1>
 <h2>Java Developer | Enterprise Security | IAM</h2>
 <p>Building enterprise automation, integrations and
 secure identity management solutions.</p>

 <div>
  <span class="tag">Coupa</span>
  <span class="tag">PeopleSoft</span>
  <span class="tag">OneStream</span>
  <span class="tag">Java</span>
 </div>

 <div class="stats">
  <div class="stat"><strong>5+</strong>Years Experience</div>
  <div class="stat"><strong>3</strong>Enterprise Platforms</div>
 </div>

 <button onclick="document.getElementById('experience').scrollIntoView()">
  Explore My Resume ↓
 </button>
 <button onclick="window.print()">Download / Print Resume</button>
</header>

<section id="about">
 <h3>01 / About Me</h3>
 <div class="card">
  <p>
   Software Developer with experience in Coupa, PeopleSoft,
   OneStream and Java. Focused on enterprise automation,
   system integrations, security frameworks and identity
   lifecycle management.
  </p>
  <p>
   Experienced in transforming manual processes into
   automated workflows and developing solutions for
   enterprise security and operational efficiency.
  </p>
 </div>
</section>

<section id="experience">
 <h3>02 / Professional Experience</h3>
 <div class="card">
  <h4>Software Developer</h4>
  <strong>TransUnion Global Technology Center LLP, Pune</strong>
  <p>May 2021 – Present</p>

  <h4>Coupa P2P & Security Management</h4>
  <ul>
   <li>Managed end-to-end Coupa P2P workflows and integration
   between procurement and financial modules.</li>
   <li>Implemented user access controls and security roles
   aligned with global policies and SOX compliance.</li>
   <li>Engineered REST API automation for integration error
   resolution and error handling.</li>
  </ul>

  <h4>PeopleSoft Development & Security</h4>
  <ul>
   <li>Developed PeopleCode automation for error resolution
   and data validation.</li>
   <li>Managed security profiles, permission lists and roles
   across Finance and Supply Chain.</li>
   <li>Worked on PeopleSoft Classic to Fluid UI upgrades.</li>
  </ul>

  <h4>OneStream Automation & IAM Integration</h4>
  <ul>
   <li>Integrated OneStream with IDMart for automated
   Joiner-Mover-Leaver lifecycle management.</li>
   <li>Developed BRAPI business rules to process JSON
   payloads into CSV for profile and group assignments.</li>
   <li>Automated 90-day inactivity monitoring and
   HR-triggered user termination workflows.</li>
  </ul>
 </div>
</section>

<section id="skills">
 <h3>03 / Technical Skills</h3>
 <div class="card">
  <div class="skill">Java<div class="bar"><div class="fill" data-width="85%"></div></div></div>
  <div class="skill">PeopleCode<div class="bar"><div class="fill" data-width="80%"></div></div></div>
  <div class="skill">REST API<div class="bar"><div class="fill" data-width="85%"></div></div></div>
  <div class="skill">SpringBoot MVC<div class="bar"><div class="fill" data-width="75%"></div></div></div>
  <div class="skill">HTML / CSS / JavaScript<div class="bar"><div class="fill" data-width="75%"></div></div></div>
  <p>Platforms: Coupa P2P, PeopleSoft, OneStream</p>
  <p>Languages: Java, VB.NET, ASP.NET, PeopleCode, PHP</p>
  <p>Backend: SpringBoot MVC, Hibernate, MySQL</p>
  <p>Tools: REST API, Unix, VS Code, STS</p>
  <p>Frontend: HTML5, CSS3, JavaScript, Bootstrap, JSP</p>
 </div>
</section>

<section id="education">
 <h3>04 / Education & Certifications</h3>
 <div class="card">
  <h4>Diploma in Advanced Computing (PG-DAC)</h4>
  <p>C-DAC ACTS, Pune | Grade A | 2021</p>
  <h4>Bachelor of Engineering – Computer Science</h4>
  <p>MGM College of Engineering | CGPA 8.77 | 2018</p>
 </div>
</section>

<section id="contact">
 <h3>05 / Contact</h3>
 <div class="card">
  <p>Email: <a href="mailto:palanwars@gmail.com">palanwars@gmail.com</a></p>
  <p>Phone: <a href="tel:+918381099576">+91 8381099576</a></p>
  <p>LinkedIn:
  <a href="https://linkedin.com/in/sainath-palanwar-081240a6/" target="_blank">
  View LinkedIn Profile</a></p>
 </div>
</section>

<footer>
 © 2026 Sainath Palanwar · Built with Python & Flask
</footer>
</div>

<script>
function toggleTheme() {
 document.body.classList.toggle("light");
}
window.addEventListener("load", function() {
 document.querySelectorAll(".fill").forEach(function(el) {
  el.style.width = el.dataset.width;
 });
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    app.run()
