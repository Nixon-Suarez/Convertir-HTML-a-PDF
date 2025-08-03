import pdfkit

# Configura la ruta a wkhtmltopdf
config = pdfkit.configuration(wkhtmltopdf='C:/Program Files/wkhtmltopdf/bin/wkhtmltopdf.exe')

# HTML proporcionado
html_content = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CV Nixon Yamid Suarez Mejia</title>
  <style>
    :root {
      --primary-color: #2d3436;
      --accent-color: #0a3d62;
      --bg-color: #f5f6fa;
    }
    body {
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background-color: var(--bg-color);
      margin: 0;
      padding: 40px;
      color: var(--primary-color);
      line-height: 1.6;
    }
    h1 {
      font-size: 32px;
      margin-bottom: 4px;
      color: var(--accent-color);
    }
    h2 {
      font-size: 20px;
      margin-top: 40px;
      color: var(--accent-color);
      border-bottom: 1px solid #dcdde1;
      padding-bottom: 5px;
    }
    p, li {
      font-size: 14px;
    }
    a {
      color: var(--accent-color);
      text-decoration: none;
    }
    a:hover {
      text-decoration: underline;
    }
    .section {
      margin-top: 20px;
    }
    .skills-list, .soft-skills-list {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 4px;
      margin-top: 10px;
    }
    .contact p {
      margin: 2px 0;
    }
    .value-proposition {
      background: #dff9fb;
      padding: 15px;
      border-left: 4px solid var(--accent-color);
      margin-top: 20px;
      font-size: 14px;
    }
  </style>
</head>
<body>
  <h1>Nixon Yamid Suarez Mejia</h1>
  <div class="contact">
    <p>Dirección: Calle 37B BIS SUR #51B 48, Bogotá, Colombia</p>
    <p>Teléfono: +57 304 400 4597</p>
    <p>Correo: nixonYamidSuarezMejia@gmail.com</p>
    <p>LinkedIn: <a href="https://www.linkedin.com/in/nixon-suarez-3b31b226a/">linkedin.com/in/nixon-suarez</a></p>
    <p>GitHub: <a href="https://github.com/Nixon-Suarez">github.com/Nixon-Suarez</a></p>
  </div>

  <div class="value-proposition">
    <strong>Propuesta de Valor:</strong> Soy estudiante de Ingeniería de Sistemas (actualmente en 5º semestre) con experiencia en QA y una fuerte orientación hacia el desarrollo web. Me apasiona crear soluciones funcionales y bien estructuradas, combinando conocimientos de testing con habilidades en desarrollo frontend y backend. Actualmente me estoy formando en tecnologías como HTML, CSS, JavaScript, Bootstrap, Tailwind, Python, PHP, Laravel y Django, y aplico herramientas como Selenium y Postman para asegurar la calidad de los productos. Mi objetivo profesional es crecer como desarrollador web y aportar valor en equipos dinámicos donde pueda seguir aprendiendo, colaborar y crear software de impacto.
  </div>

  <h2>Perfil Profesional</h2>
  <p>Analista de Calidad (QA) con experiencia en pruebas automatizadas, pruebas funcionales manuales y validación de APIs. Estudiante de Ingeniería de Sistemas (5º semestre) con sólida formación técnica en bases de datos y desarrollo de software. Dominio de herramientas como Selenium, Postman y Power BI, y en formación activa en tecnologías de desarrollo web frontend y backend. Motivado por el aprendizaje continuo y el crecimiento profesional como desarrollador web.</p>

  <h2>Experiencia Profesional</h2>
  <p><strong>Analista de Calidad (QA)</strong><br>
  INTELCOST SAS, Bogotá, Colombia<br>
  Jun 2024 – Actualidad</p>
  <ul>
    <li>Encargado del sistema de pruebas automatizadas usando Selenium.</li>
    <li>Diseño e implementación de pruebas funcionales e integradas.</li>
    <li>Validación de APIs mediante Postman.</li>
    <li>Ejecución de pruebas manuales para asegurar cumplimiento de requerimientos.</li>
    <li>Documentación de errores y colaboración en el ciclo de vida del software.</li>
  </ul>

  <h2>Formación Académica</h2>
  <p><strong>Ingeniería de Sistemas</strong><br>
  UCompensar - Fundación Universitaria Compensar, Bogotá (En curso – 5º semestre)</p>
  <p><strong>Técnica Profesional en Operación y Mantenimiento de Bases de Datos</strong><br>
  UCompensar - Fundación Universitaria Compensar, Bogotá (2025)</p>
  <ul>
    <li>Diseño, desarrollo y mantenimiento de bases de datos.</li>
    <li>Modelado de datos, consultas optimizadas y PL/SQL.</li>
  </ul>

  <section class="section">
  <h2 class="section-title">Certificaciones</h2>
  <ul class="list">
    <li><strong>Introducción a las habilidades profesionales en el desarrollo de software</strong> – LinkedIn, May 2023</li>
    <li><strong>Fundamentos esenciales de la programación</strong> – LinkedIn, Apr 2023</li>
    <li><strong>Administrador de servidores</strong> – Fundación Carlos Slim, Abr 2025</li>
    <li><strong>Administrar espacios de trabajo y modelos semánticos en Power BI</strong> – Microsoft, Mar 2025</li>
    <li><strong>Crear informes y objetos visuales en Power BI</strong> – Microsoft, Mar 2025</li>
    <li><strong>Modelar datos con Power BI</strong> – Microsoft, Mar 2025</li>
    <li><strong>Introducción al análisis de datos de Microsoft</strong> – Microsoft, Feb 2025</li>
    <li><strong>Preparación de datos para el análisis con Power BI</strong> – Microsoft, Feb 2025</li>
    <li><strong>Database Programming with PL/SQL</strong> – Oracle Database Academy, Oct 2024</li>
    <li><strong>Database Programming with SQL</strong> – Oracle Database Academy, Abr 2024</li>
    <li><strong>Oracle Database Foundations Certified Junior Associate</strong> – Oracle Database Academy, Oct 2023</li>
    <li><strong>Cisco Certified Network Associate Cyber Ops (CCNA)</strong> – Cisco, Sep 2024</li>
    <li><strong>Scrum Fundamentals Certified (SFC)</strong> – SCRUMstudy, Ago 2024</li>
    <li><strong>PCAP: Programming Essentials in Python</strong> – OpenEDG Python Institute, Oct 2023</li>
    <li><strong>MATLAB Onramp</strong> – MathWorks, Sep 2023</li>
    <li><strong>ENGLISH DOES WORK - LEVEL 13</strong> – SENA, Jun 2023</li>
  </ul>
</section>


  <h2>Habilidades Técnicas</h2>
  <div class="skills-list">
    <p><strong>Lenguajes:</strong> Python, PHP, HTML, CSS, JavaScript</p>
    <p><strong>Frameworks:</strong> Laravel, Django, Bootstrap, Tailwind CSS</p>
    <p><strong>Testing:</strong> Selenium, Postman</p>
    <p><strong>Bases de Datos:</strong> Oracle, MySQL, SQL Server, PL/SQL</p>
    <p><strong>Análisis:</strong> Power BI</p>
    <p><strong>Metodologías:</strong> Scrum, SDLC</p>
  </div>

  <h2>Habilidades Profesionales</h2>
  <div class="soft-skills-list">
    <p>Pensamiento lógico y resolución de problemas</p>
    <p>Aprendizaje autónomo y adaptabilidad</p>
    <p>Enfoque en calidad y mejora continua</p>
    <p>Trabajo en equipo multidisciplinario</p>
    <p>Comunicación efectiva y colaboración</p>
  </div>

  <h2>Idiomas</h2>
  <ul>
    <li>Español: Nativo</li>
    <li>Inglés: Intermedio</li>
  </ul>
</body>
</html>
"""

options = {
    'page-size': 'A4',
    'margin-top': '10mm',
    'margin-right': '10mm',
    'margin-bottom': '10mm',
    'margin-left': '10mm',
    'encoding': "UTF-8",
    'no-stop-slow-scripts': '',
    'enable-local-file-access': '',
}

# Generar el PDF
pdfkit.from_string(html_content, 'CV_Nixon_Yamid_Suarez_Mejia.pdf', options=options, configuration=config)