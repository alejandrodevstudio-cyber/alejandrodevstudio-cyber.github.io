# ALEDEV / Developer Studio

Bilingual static professional portfolio. Six public engineering repositories, three interactive demos, five Python CLI applications and 955 locally validated test cases across the projects. Counts do not indicate exhaustive coverage or independent mastery.

## Local development

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/ and http://127.0.0.1:8000/es/. No runtime dependencies. Language versions are static, so navigation works without JavaScript.

## Validation

```sh
python -m unittest discover -s tests -v
```

CI checks local HTML references and project links; remote availability and browser accessibility require separate verification. Featured application previews use actual screenshots, optimized locally as WebP. Number Challenge shows session configuration. Both language versions include downloadable PDF CVs in `assets/cv/`, linked from the hero and contact sections. These public PDFs retain the owner-approved contact phone number.

## Deployment

GitHub Pages: deploy from main, root directory.
