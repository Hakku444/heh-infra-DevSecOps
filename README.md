# heh-infra-DevSecOps

Livraison continue d'une application Flask sur Kubernetes (EKS) avec GitHub Actions, Amazon ECR et Argo CD.


## Structure du dépôt

```text
heh-infra-DevSecOps/
├── .github/workflows/
│   ├── pr-checks.yml
│   ├── ci-main.yml
│   └── promote-prod.yml
├── app/
│   ├── app.py
│   ├── test_app.py
│   ├── requirements.txt
│   └── requirements-dev.txt
├── deploy/
│   ├── staging/
│   │   ├── deployment.yaml
│   │   ├── service.yaml
│   │   └── kustomization.yaml
│   ├── prod/
│   └── argocd/
├── docs/
│   └── journal_ia.md
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```



## Lancer en local

```bash
pip install -r app/requirements-dev.txt
pytest app --cov=app --cov-fail-under=80
docker build -t flask-demo --build-arg APP_VERSION=local .
docker run --rm -p 8080:8080 flask-demo
```


## Problèmes rencontrés et solutions

| Date | Fiche | Problème | Résolution |
| --- | ---: | --- | --- |
| 16/12/2026 | 3 | pip-audit bloque la PR : Flask 3.0.3 vulnérable (PYSEC-2026-2151). | Mise à jour vers Flask 3.1.3. |
| 16/12/2026 | 3 | `Gitleaks` sans droit de lecture des PR. | Ajout de `pull-requests: read`. |


## Durée des fiches

| Fiche | Durée |
| ---: | --- |
| 1 | 10min  |
| 2 | 40min  |
| 3 | 1h     |
| 4 | ---    |

