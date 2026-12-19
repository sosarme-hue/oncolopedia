# Oncolopedia: código fuente y publicación

- Fuente de la web: esta rama (`claude/project-thread-juulw1` de sosarme-hue/oncolopedia).
- Web publicada: rama `main` del mismo repo = contenido de `dist/` (lo que genera `python3 build.py`).
- Dependencias: `pip install markdown pillow`.
- Blog: `src/es/blog/AAAA-MM-DD-slug.md` y `src/en/blog/AAAA-MM-DD-slug.md`. Front-matter: title, desc y, en la versión ES, `en: <slug-en sin fecha>`.
- Comprobar enlaces: `python3 tools/links.py dist` (debe dar «0 rotos»).
- Publicar: copiar `dist/` a un clon de `main` (manteniendo `.git`), commit, push y desplegar con Hostinger
  `hosting_git_deploy-website-repository` (username u235595016, dominio oncolopedia.com, repo https://github.com/sosarme-hue/oncolopedia.git, rama main, directory vacío).
  Comprobar con `hosting_files_list-website-and-directories`.

- Blog: el 4-12-2026 Alex autorizó que las entradas del blog programadas (cada tres días) se publiquen solas, sin esperar vista previa. El resto de cambios de la web siguen necesitando su sí.
- build.py llama al final a /mnt/project-files/eventos-pedias/oncolopedia-postbuild/postbuild.py, que repone Exámenes y Congresos. Si no lo encuentra, avisa: no publiques así.
- Antes de cada ronda: `python3 tools/externos.py capturar /home/user/onco-site` (tras git pull de main) para guardar bloques que otros hilos añadan en main (p. ej. prevenir.si); build.py los repone. Revisa también `git log` de main por si hay cambios directos que haya que pasar a la fuente.
